from io import BytesIO

import pandas as pd
from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Brand, SizeChart, SizeChartRow, SizeMeasurement
from app.schemas import FeedbackRequest, RecommendationRequest
from app.seed import seed_database
from app.services.converter import convert_shoe_size
from app.services.recommender import recommend_size
from app.services.units import to_cm

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SizeMate", version="0.1")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

BRAND_RESEARCH = {
    "Nike": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchNikeDetail",
        "sources": [
            {
                "label_key": "researchNikeUsSource",
                "label_th": "ตารางเสื้อผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-tops-alpha",
            },
            {
                "label_key": "researchNikeUkSource",
                "label_th": "ตารางเสื้อผู้หญิง — UK",
                "url": "https://www.nike.com/gb/size-fit/womens-tops-alpha",
            },
        ],
    },
    "New Balance": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchNewBalanceDetail",
        "sources": [
            {
                "label_key": "researchNewBalanceApparelSource",
                "label_th": "ตารางเสื้อผ้า — US (ไม่ระบุหน่วย)",
                "url": "https://www.newbalance.com/sizechart-apparel.html",
            },
            {
                "label_key": "researchNewBalanceShoesSource",
                "label_th": "ตารางรองเท้า — US",
                "url": "https://www.newbalance.com/size-guide.html",
            },
        ],
    },
    "ASICS": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchAsicsDetail",
        "sources": [
            {
                "label_key": "researchAsicsUsSource",
                "label_th": "ตารางไซซ์ — US (หน่วยนิ้ว)",
                "url": "https://www.asics.com/us/en-us/aligned-size-charts/",
            },
            {
                "label_key": "researchAsicsUkSource",
                "label_th": "คู่มือไซซ์ — UK (ไม่ระบุหน่วย)",
                "url": "https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/",
            },
        ],
    },
    "Uniqlo": {
        "status": "checked",
        "status_key": "researchCheckedStatus",
        "detail_key": "researchCheckedDetail",
        "sources": [],
    },
    "Adidas": {
        "status": "checked",
        "status_key": "researchCheckedStatus",
        "detail_key": "researchCheckedDetail",
        "sources": [],
    },
    "Zara": {
        "status": "checked",
        "status_key": "researchCheckedStatus",
        "detail_key": "researchCheckedDetail",
        "sources": [],
    },
    "H&M": {
        "status": "checked",
        "status_key": "researchCheckedStatus",
        "detail_key": "researchCheckedDetail",
        "sources": [],
    },
    "COS": {
        "status": "checked",
        "status_key": "researchCheckedStatus",
        "detail_key": "researchCheckedDetail",
        "sources": [],
    },
    "Levi's": {
        "status": "pending",
        "status_key": "researchPendingStatus",
        "detail_key": "researchPendingDetail",
        "sources": [],
    },
    "Puma": {
        "status": "pending",
        "status_key": "researchPendingStatus",
        "detail_key": "researchPendingDetail",
        "sources": [],
    },
}

DEFAULT_BRAND_RESEARCH = {
    "status": "pending",
    "status_key": "researchPendingStatus",
    "detail_key": "researchPendingDetail",
    "sources": [],
}


@app.on_event("startup")
def startup() -> None:
    db = next(get_db())
    try:
        seed_database(db)
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    brands = db.query(Brand).order_by(Brand.name).all()
    chart_sources = {brand.id: [] for brand in brands}
    brand_research = {
        brand.id: BRAND_RESEARCH.get(brand.name, DEFAULT_BRAND_RESEARCH)
        for brand in brands
    }
    research_counts = {
        status: sum(item["status"] == status for item in brand_research.values())
        for status in ("partial", "checked", "pending")
    }
    sample_brand_ids = set()
    source_type_labels = {
        "official": "sourceOfficial",
        "marketplace": "sourceMarketplace",
        "user_submitted": "sourceUser",
    }

    for chart in db.query(SizeChart).order_by(SizeChart.brand_id, SizeChart.category).all():
        if chart.source_type == "sample" or "example.com" in chart.source_url:
            sample_brand_ids.add(chart.brand_id)
            continue
        if (
            chart.status != "verified"
            or not chart.source_url.startswith(("https://", "http://"))
        ):
            continue
        chart_sources[chart.brand_id].append(
            {
                "category": chart.category,
                "gender": chart.gender,
                "region": chart.region,
                "source_type": source_type_labels.get(chart.source_type, "sourceUnknown"),
                "url": chart.source_url,
            }
        )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "brands": brands,
            "chart_sources": chart_sources,
            "brand_research": brand_research,
            "research_counts": research_counts,
            "sample_brand_ids": sample_brand_ids,
        },
    )


@app.get("/api/v1/brands")
def list_brands(q: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Brand)
    if q:
        query = query.filter(Brand.name.ilike(f"%{q}%"))
    brands = query.order_by(Brand.name).all()
    return [
        {
            "id": brand.id,
            "name": brand.name,
            "origin_region": brand.origin_region,
            "fit_note": brand.fit_note,
            "logo_url": brand.logo_url,
        }
        for brand in brands
    ]


@app.get("/api/v1/brands/{brand_id}/charts")
def brand_charts(brand_id: int, db: Session = Depends(get_db)):
    brand = db.get(Brand, brand_id)
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")
    charts = (
        db.query(SizeChart)
        .filter(SizeChart.brand_id == brand_id)
        .order_by(SizeChart.category, SizeChart.priority.desc())
        .all()
    )
    return [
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
    ]


@app.post("/api/v1/recommend")
def recommend(payload: RecommendationRequest, db: Session = Depends(get_db)):
    brand = db.get(Brand, payload.brand_id)
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")

    if payload.category == "shoes" and "foot_length" in payload.measurements:
        payload.measurements["foot_length"] = to_cm(payload.measurements["foot_length"], payload.unit)
    else:
        payload.measurements = {
            key: to_cm(value, payload.unit)
            for key, value in payload.measurements.items()
        }

    if payload.category == "shoes":
        height = payload.measurements.get("foot_length")
        if height is not None and (height < 10 or height > 40):
            raise HTTPException(status_code=422, detail="Foot length must be between 10 and 40 cm")
    else:
        height = payload.measurements.get("height")
        if height is not None and (height < 50 or height > 250):
            raise HTTPException(status_code=422, detail="Height must be between 50 and 250 cm")

    chart = (
        db.query(SizeChart)
        .filter(
            SizeChart.brand_id == payload.brand_id,
            SizeChart.category == payload.category,
            SizeChart.status == "verified",
        )
        .order_by(SizeChart.priority.desc())
        .first()
    )
    if not chart:
        raise HTTPException(status_code=404, detail="Verified chart not found")

    chart_rows = []
    for row in chart.rows:
        measures = {
            measurement.measure_key: {
                "min": float(measurement.min_value),
                "max": float(measurement.max_value),
            }
            for measurement in row.measurements
        }
        from app.services.recommender import Range
        chart_rows.append(
            {
                "size_label": row.size_label,
                "measures": {
                    key: Range(value["min"], value["max"])
                    for key, value in measures.items()
                },
            }
        )

    recommendations = recommend_size(
        payload.measurements,
        chart_rows,
        payload.category,
        payload.fit_preference,
        chart.measurement_type,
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

    conversions = {}
    if payload.category == "shoes" and payload.measurements.get("foot_length"):
        conversions = convert_shoe_size(payload.measurements["foot_length"] * 10)

    return {
        "brand": brand.name,
        "brand_logo_url": brand.logo_url,
        "chart_source": {
            "type": chart.source_type,
            "region": chart.region,
            "updated": chart.effective_date.isoformat(),
            "url": chart.source_url,
        },
        "recommendations": recommendations[:3],
        "note": note,
        "conversions": conversions,
    }


@app.get("/api/v1/convert")
def convert_size(
    category: str,
    size: str = "",
    gender: str = "unisex",
    from_region: str = Query("US", alias="from"),
):
    if category == "shoes":
        try:
            numeric = float(size)
        except ValueError:
            raise HTTPException(status_code=422, detail="Size must be numeric")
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
        return convert_shoe_size(cm * 10)
    return {
        "note": "การแปลงนี้ใช้ค่ามาตรฐานทั่วไป และค่าของแต่ละแบรนด์อาจต่างออกไป",
        "from": f"{from_region} {size}",
        "equivalents": {"UK": "Approx.", "EU": "Approx.", "JP": "Approx.", "KR": "Approx.", "CN": "Approx."},
    }


@app.post("/api/v1/feedback")
def feedback(payload: FeedbackRequest):
    return {"received": True, "feedback": payload.fit_result}


@app.post("/api/v1/admin/charts/import")
async def import_charts(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename:
        raise HTTPException(status_code=422, detail="File name is required")
    content = await file.read()
    try:
        if file.filename.lower().endswith(".csv"):
            frame = pd.read_csv(BytesIO(content))
        else:
            frame = pd.read_excel(BytesIO(content))
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Could not read file: {exc}") from exc

    required = {"brand", "category", "gender", "size", "measure_key", "min_value", "max_value"}
    if not required.issubset(frame.columns):
        raise HTTPException(status_code=422, detail=f"Missing columns: {', '.join(sorted(required - set(frame.columns)))}")

    imported = 0
    for (brand_name, category, gender), group in frame.groupby(["brand", "category", "gender"]):
        brand = db.query(Brand).filter(Brand.name == brand_name).first()
        if not brand:
            brand = Brand(name=str(brand_name), origin_region="UN")
            db.add(brand)
            db.flush()
        chart = SizeChart(
            brand_id=brand.id,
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
        db.add(chart)
        db.flush()
        for sort_order, (size_label, size_group) in enumerate(group.groupby("size")):
            row = SizeChartRow(size_chart_id=chart.id, size_label=str(size_label), sort_order=sort_order)
            db.add(row)
            db.flush()
            for _, measurement in size_group.iterrows():
                db.add(SizeMeasurement(row_id=row.id, measure_key=str(measurement["measure_key"]), min_value=float(measurement["min_value"]), max_value=float(measurement["max_value"])))
            imported += 1
    db.commit()
    return {"imported_rows": imported}
