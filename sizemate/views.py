import json
from io import BytesIO

import pandas as pd
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from app.measurement_guides import resolve_how_to_measure_url, resolve_measurement_guide
from app.services.converter import convert_shoe_size
from app.services.known_fit import body_from_worn_size, size_comparison
from app.services.recommender import CATEGORY_WEIGHTS, Range, recommend_size
from app.services.units import to_cm
from sizemate.charts import pick_verified_chart
from sizemate.home_context import build_home_context
from sizemate.provenance import SOURCE
from sizemate.models import Brand, SizeChart, SizeChartRow, SizeMeasurement


def home(request):
    return render(request, "index.html", build_home_context())


@require_GET
def source_notice(request):
    return JsonResponse(SOURCE)


@require_GET
def list_brands(request):
    query = Brand.objects.all()
    q = request.GET.get("q")
    if q:
        query = query.filter(name__icontains=q)
    return JsonResponse(
        [
            {
                "id": brand.id,
                "name": brand.name,
                "origin_region": brand.origin_region,
                "fit_note": brand.fit_note,
                "logo_url": brand.logo_url,
            }
            for brand in query.order_by("name")
        ],
        safe=False,
    )


@require_GET
def brand_charts(request, brand_id: int):
    try:
        brand = Brand.objects.get(pk=brand_id)
    except Brand.DoesNotExist as exc:
        raise Http404("Brand not found") from exc
    charts = SizeChart.objects.filter(brand=brand).order_by("category", "-priority")
    return JsonResponse(
        [
            {
                "id": chart.id,
                "category": chart.category,
                "gender": chart.gender,
                "region": chart.region,
                "status": chart.status,
                "source_url": chart.source_url,
                "effective_date": chart.effective_date.isoformat(),
            }
            for chart in charts
        ],
        safe=False,
    )


@require_GET
def measurement_guide(request, brand_id: int):
    try:
        brand = Brand.objects.get(pk=brand_id)
    except Brand.DoesNotExist as exc:
        raise Http404("Brand not found") from exc

    category = request.GET.get("category")
    gender = request.GET.get("gender", "unisex")
    if category not in {"tops", "pants", "dress", "shoes"}:
        return _json_error("Invalid category", 422)

    chart = pick_verified_chart(brand_id=brand.id, category=category, gender=gender)
    measurement_type = chart.measurement_type if chart is not None else "body"

    meta = resolve_measurement_guide(
        brand_name=brand.name,
        category=category,
        gender=gender,
        measurement_type=measurement_type,
    )
    return JsonResponse(
        {
            "brand": brand.name,
            "category": category,
            "gender": gender,
            "guide_id": meta.guide_id,
            "measurement_type": meta.measurement_type,
            "field_labels": meta.field_labels,
            "match_note_key": meta.match_note_key,
            "chart_available": chart is not None,
            "source_url": chart.source_url if chart is not None else None,
            "how_to_measure_url": resolve_how_to_measure_url(
                brand_name=brand.name, category=category, gender=gender
            ),
            "chart_region": chart.region if chart is not None else None,
            "allows_garment_input": chart is not None and chart.measurement_type == "garment",
            "garment_ease_cm": float(chart.garment_ease_cm) if chart is not None else None,
        }
    )


def _json_error(message: str, status: int) -> JsonResponse:
    return JsonResponse({"detail": message}, status=status)


@require_GET
def brand_sizes(request, brand_id: int):
    try:
        Brand.objects.get(pk=brand_id)
    except Brand.DoesNotExist:
        return _json_error("Brand not found", 404)
    category = request.GET.get("category", "tops")
    gender = request.GET.get("gender", "unisex")
    picked = pick_verified_chart(brand_id=brand_id, category=category, gender=gender)
    if picked is None:
        return JsonResponse({"chart_available": False, "sizes": []})
    labels = list(
        SizeChartRow.objects.filter(chart_id=picked.pk).order_by("sort_order").values_list("size_label", flat=True)
    )
    return JsonResponse({"chart_available": True, "sizes": labels})


@csrf_exempt
@require_POST
def recommend(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return _json_error("Invalid JSON body", 422)

    brand_id = payload.get("brand_id")
    category = payload.get("category")
    gender = payload.get("gender", "unisex")
    unit = payload.get("unit", "cm")
    fit_preference = payload.get("fit_preference", "regular")
    measurement_input = payload.get("measurement_input", "body")
    measurements = dict(payload.get("measurements") or {})
    known_fit = payload.get("known_fit") or None
    if measurement_input not in {"body", "garment_flat"}:
        return _json_error("Invalid measurement_input", 422)

    try:
        brand = Brand.objects.get(pk=brand_id)
    except (Brand.DoesNotExist, TypeError):
        return _json_error("Brand not found", 404)

    known_fit_meta = None
    worn_chart = None
    worn_size_label = ""
    if known_fit:
        try:
            worn_brand = Brand.objects.get(pk=known_fit.get("brand_id"))
        except (Brand.DoesNotExist, TypeError, AttributeError):
            return _json_error("Brand not found", 404)
        worn_size_label = str(known_fit.get("size_label") or "")
        worn_picked = pick_verified_chart(brand_id=worn_brand.id, category=category, gender=gender)
        if worn_picked is None:
            return _json_error("Known chart not found", 404)
        worn_chart = SizeChart.objects.filter(pk=worn_picked.pk).prefetch_related("rows__measurements").first()
        measurements = body_from_worn_size(worn_chart, worn_size_label)
        if measurements is None:
            return _json_error("Known size not found", 404)
        measurement_input = "body"
        known_fit_meta = {"brand": worn_brand.name, "size": worn_size_label}
    elif category == "shoes" and "foot_length" in measurements:
        measurements["foot_length"] = to_cm(measurements["foot_length"], unit)
    else:
        measurements = {key: to_cm(value, unit) for key, value in measurements.items()}

    if category == "shoes":
        foot = measurements.get("foot_length")
        if foot is not None and (foot < 10 or foot > 40):
            return _json_error("Foot length must be between 10 and 40 cm", 422)
    else:
        height = measurements.get("height")
        if height is not None and (height < 50 or height > 250):
            return _json_error("Height must be between 50 and 250 cm", 422)

    picked = pick_verified_chart(brand_id=brand.id, category=category, gender=gender)
    if picked is None:
        return _json_error("Verified chart not found", 404)
    chart = SizeChart.objects.filter(pk=picked.pk).prefetch_related("rows__measurements").first()
    if measurement_input == "garment_flat" and chart.measurement_type != "garment":
        return _json_error("Garment measurements are only supported for garment charts", 422)

    garment_ease = float(chart.garment_ease_cm or 0)
    if chart.measurement_type == "garment" and garment_ease <= 0:
        garment_ease = 4.0

    chart_rows = []
    for row in chart.rows.all():
        measures = {
            measurement.measure_key: {
                "min": float(measurement.min_value),
                "max": float(measurement.max_value),
            }
            for measurement in row.measurements.all()
        }
        chart_rows.append(
            {
                "size_label": row.size_label,
                "measures": {
                    key: Range(value["min"], value["max"]) for key, value in measures.items()
                },
            }
        )

    recommendations = recommend_size(
        measurements,
        chart_rows,
        category,
        fit_preference,
        chart.measurement_type,
        measurement_input,
        garment_ease,
    )
    recommendations = [item for item in recommendations if item["coverage"] >= 0.5]
    if not recommendations:
        recommendations = [{"size": "Unknown", "confidence": 0.0, "coverage": 0.0}]

    top = recommendations[0]
    note = None
    if top["confidence"] < 60:
        note = "ไม่มีไซต์ที่พอดี"
    elif len(recommendations) > 1 and abs(top["confidence"] - recommendations[1]["confidence"]) <= 10:
        note = f"อยู่ระหว่าง {recommendations[1]['size']} และ {top['size']}"

    if known_fit_meta and worn_chart is not None and top["size"] != "Unknown":
        known_fit_meta["comparison"] = size_comparison(
            worn_chart,
            worn_size_label,
            chart,
            top["size"],
            CATEGORY_WEIGHTS[category],
        )

    conversions = {}
    if category == "shoes" and measurements.get("foot_length"):
        conversions = convert_shoe_size(measurements["foot_length"] * 10)

    return JsonResponse(
        {
            "brand": brand.name,
            "brand_logo_url": brand.logo_url,
            "known_fit": known_fit_meta,
        "chart_source": {
            "type": chart.source_type,
            "region": chart.region,
            "updated": chart.effective_date.isoformat(),
            "url": chart.source_url,
            "measurement_type": chart.measurement_type,
            "measurement_input": measurement_input,
            "garment_ease_cm": garment_ease if chart.measurement_type == "garment" else 0,
        },
            "recommendations": recommendations[:3],
            "note": note,
            "conversions": conversions,
        }
    )


@require_GET
def convert_size(request):
    category = request.GET.get("category", "")
    size = request.GET.get("size", "")
    gender = request.GET.get("gender", "unisex")
    from_region = request.GET.get("from", "US")

    if category == "shoes":
        try:
            numeric = float(size)
        except ValueError:
            return _json_error("Size must be numeric", 422)
        region = from_region.upper()
        cm = numeric
        if region == "US":
            us_men = numeric - 1.5 if gender.lower() == "women" else numeric
            cm = (us_men + 22) / 3 * 2.54
        elif region == "UK":
            cm = (numeric + 23) / 3 * 2.54
        elif region == "EU":
            cm = (numeric - 2) / 1.5
        elif region in ("KR", "CN", "MONDOPOINT"):
            cm = numeric / 10
        return JsonResponse(convert_shoe_size(cm * 10))
    return JsonResponse(
        {
            "note": "การแปลงนี้ใช้ค่ามาตรฐานทั่วไป และค่าของแต่ละแบรนด์อาจต่างออกไป",
            "from": f"{from_region} {size}",
            "equivalents": {
                "UK": "Approx.",
                "EU": "Approx.",
                "JP": "Approx.",
                "KR": "Approx.",
                "CN": "Approx.",
            },
        }
    )


@csrf_exempt
@require_POST
def feedback(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return _json_error("Invalid JSON body", 422)
    fit_result = payload.get("fit_result", "fits")
    return JsonResponse({"received": True, "feedback": fit_result})


@csrf_exempt
@require_POST
def import_charts(request):
    upload = request.FILES.get("file")
    if upload is None or not upload.name:
        return _json_error("File name is required", 422)
    content = upload.read()
    try:
        if upload.name.lower().endswith(".csv"):
            frame = pd.read_csv(BytesIO(content))
        else:
            frame = pd.read_excel(BytesIO(content))
    except Exception as exc:
        return _json_error(f"Could not read file: {exc}", 422)

    required = {"brand", "category", "gender", "size", "measure_key", "min_value", "max_value"}
    if not required.issubset(frame.columns):
        missing = ", ".join(sorted(required - set(frame.columns)))
        return _json_error(f"Missing columns: {missing}", 422)

    imported = 0
    for (brand_name, category, gender), group in frame.groupby(["brand", "category", "gender"]):
        brand, _ = Brand.objects.get_or_create(
            name=str(brand_name),
            defaults={"origin_region": "UN", "fit_note": None, "logo_url": None},
        )
        chart = SizeChart.objects.create(
            brand=brand,
            category=str(category),
            gender=str(gender),
            region="UN",
            measurement_type="body",
            source_type="user_submitted",
            source_url="",
            effective_date=pd.Timestamp.today().date(),
            version=1,
            status="draft",
            priority=50,
        )
        for sort_order, (size_label, size_group) in enumerate(group.groupby("size")):
            row = SizeChartRow.objects.create(
                chart=chart,
                size_label=str(size_label),
                sort_order=sort_order,
            )
            for _, measurement in size_group.iterrows():
                SizeMeasurement.objects.create(
                    row=row,
                    measure_key=str(measurement["measure_key"]),
                    min_value=float(measurement["min_value"]),
                    max_value=float(measurement["max_value"]),
                )
            imported += 1
    return JsonResponse({"imported_rows": imported})