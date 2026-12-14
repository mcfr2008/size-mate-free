from io import BytesIO

import pandas as pd
from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import case, select
from sqlalchemy.orm import Session

from app.brand_source_catalog import catalog_entries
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
    "Adidas": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchAdidasDetail",
        "sources": [
            {
                "label_key": "researchAdidasMenTopsSource",
                "label_th": "เสื้อผู้ชาย — US",
                "url": "https://www.adidas.com/us/help/size_charts/men-shirts_tops",
            },
            {
                "label_key": "researchAdidasWomenTopsSource",
                "label_th": "เสื้อผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-shirts_tops",
            },
            {
                "label_key": "researchAdidasMenPantsSource",
                "label_th": "กางเกงผู้ชาย — US",
                "url": "https://www.adidas.com/us/help/size_charts/men-pants_shorts",
            },
            {
                "label_key": "researchAdidasWomenPantsSource",
                "label_th": "กางเกงผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-pants_shorts",
            },
            {
                "label_key": "researchAdidasMenShoesSource",
                "label_th": "รองเท้าผู้ชาย — US",
                "url": "https://www.adidas.com/us/help/size_charts/men-shoes",
            },
            {
                "label_key": "researchAdidasWomenShoesSource",
                "label_th": "รองเท้าผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-shoes",
            },
            {
                "label_key": "researchAdidasWomenDressSource",
                "label_th": "เดรสและกระโปรงผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-dresses_skirts",
            },
            {
                "label_key": "researchAdidasHubSource",
                "label_th": "ศูนย์รวมตารางไซต์ — US",
                "url": "https://www.adidas.com/us/help/size_charts",
            },
        ],
    },
    "H&M": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchHmDetail",
        "sources": [
            {
                "label_key": "researchHmWomenSource",
                "label_th": "ตารางผู้หญิง — H&M อินโดนีเซีย",
                "url": "https://id.hm.com/en/pages/size-guide-women",
            },
            {
                "label_key": "researchHmMenSource",
                "label_th": "ตารางผู้ชาย — H&M UAE",
                "url": "https://ae.hm.com/en/fragments/pdp/size-guide/size-guide-men",
            },
            {
                "label_key": "researchHmUsSource",
                "label_th": "ศูนย์ตารางไซต์ — US",
                "url": "https://www2.hm.com/en_us/customer-service/sizeguide.html",
            },
        ],
    },
    "Puma": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchPumaDetail",
        "sources": [
            {
                "label_key": "researchPumaAuSource",
                "label_th": "ตารางสัดส่วนเสื้อผ้า — ออสเตรเลีย",
                "url": "https://au.puma.com/au/en/help/size-guide",
            },
            {
                "label_key": "researchPumaUsShoesSource",
                "label_th": "ตารางรองเท้า — US",
                "url": "https://us.puma.com/us/en/help/size-guide",
            },
            {
                "label_key": "researchPumaEuShoesSource",
                "label_th": "ตารางรองเท้า — EU",
                "url": "https://eu.puma.com/en/size-charts.html",
            },
        ],
    },
    "Nike": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchNikeDetail",
        "sources": [
            {
                "label_key": "researchNikeHubSource",
                "label_th": "ศูนย์รวมตารางไซต์ Nike",
                "url": "https://www.nike.com/size-fit",
            },
            {
                "label_key": "researchNikeWomenTopsSource",
                "label_th": "เสื้อผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-tops-alpha",
            },
            {
                "label_key": "researchNikeMenTopsSource",
                "label_th": "เสื้อผู้ชาย — US",
                "url": "https://www.nike.com/size-fit/mens-tops-alpha",
            },
            {
                "label_key": "researchNikeMenPantsSource",
                "label_th": "กางเกงผู้ชาย — US",
                "url": "https://www.nike.com/size-fit/mens-bottoms-alpha",
            },
            {
                "label_key": "researchNikeWomenPantsSource",
                "label_th": "กางเกงผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-bottoms-alpha",
            },
            {
                "label_key": "researchNikeWomenDressSource",
                "label_th": "เดรสผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-skirt-dress",
            },
            {
                "label_key": "researchNikeMenShoesSource",
                "label_th": "รองเท้าผู้ชาย — US",
                "url": "https://www.nike.com/size-fit/mens-footwear",
            },
            {
                "label_key": "researchNikeWomenShoesSource",
                "label_th": "รองเท้าผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-footwear",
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
            {
                "label_key": "researchNewBalanceEsApparelSource",
                "label_th": "ตารางเสื้อผ้า — สเปน (เซนติเมตร)",
                "url": "https://www.newbalance.com/es/customercare-sizeguide-apparel.html",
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
            {
                "label_key": "researchAsicsNzSource",
                "label_th": "คู่มือไซซ์ — NZ (เซนติเมตร)",
                "url": "https://www.asics.com/nz/en-nz/size-guide",
            },
        ],
    },
    "Uniqlo": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchUniqloDetail",
        "sources": [
            {
                "label_key": "researchUniqloThFaqSource",
                "label_th": "วิธีดูตารางไซต์ — ไทย",
                "url": "https://faq-th.uniqlo.com/articles/en_US/Knowledge/How-to-check-compare-the-size-chart",
            },
            {
                "label_key": "researchUniqloUsFaqSource",
                "label_th": "วิธีเลือกไซต์ — US",
                "url": "https://faq-us.uniqlo.com/articles/en_US/FAQ/How-can-I-figure-out-my-size",
            },
            {
                "label_key": "researchUniqloMeasurementSource",
                "label_th": "ไกด์ความยาวตามส่วนสูง — ไทย",
                "url": "https://www.uniqlo.com/th/en/special-feature/measurement",
            },
            {
                "label_key": "researchUniqloThMenChartSource",
                "label_th": "ตารางไซต์ผู้ชาย — ไทย",
                "url": "https://www.uniqlo.com/th/en/size/sizechart.html?path=men",
            },
            {
                "label_key": "researchUniqloThWomenChartSource",
                "label_th": "ตารางไซต์ผู้หญิง — ไทย",
                "url": "https://www.uniqlo.com/th/en/size/sizechart.html?path=women",
            },
            {
                "label_key": "researchUniqloJpMenDimensionSource",
                "label_th": "ヌード寸法 (สัดส่วนร่างกาย) — ญี่ปุ่น",
                "url": "https://www.uniqlo.com/jp/ja/size/dimension_men.html",
            },
            {
                "label_key": "researchUniqloJpWomenDimensionSource",
                "label_th": "ヌード寸法 (สัดส่วนร่างกาย) — ญี่ปุ่น",
                "url": "https://www.uniqlo.com/jp/ja/size/dimension_women.html",
            },
            {
                "label_key": "researchUniqloJpShoeSizeSource",
                "label_th": "ตารางรองเท้า (対応サイズ cm) — ญี่ปุ่น",
                "url": "https://www.uniqlo.com/jp/ja/size/451108_size.html",
            },
        ],
    },
    "Zara": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchZaraDetail",
        "sources": [
            {
                "label_key": "researchZaraDressGarmentSource",
                "label_th": "นำเข้าแล้ว: เดรส (flat garment cm)",
                "url": "https://www.zara.com/th/en/long-satin-dress-p07871061.html",
            },
            {
                "label_key": "researchZaraTopsGarmentSource",
                "label_th": "นำเข้าแล้ว: เสื้อผู้หญิง (flat garment cm)",
                "url": "https://www.zara.com/th/en/fitted-cotton-t-shirt-p06145101.html",
            },
            {
                "label_key": "researchZaraPantsGarmentSource",
                "label_th": "นำเข้าแล้ว: กางเกงผู้หญิง (flat garment cm)",
                "url": "https://www.zara.com/th/en/cotton-pleated-trousers-p06145100.html",
            },
            {
                "label_key": "researchZaraMenTopsGarmentSource",
                "label_th": "นำเข้าแล้ว: เสื้อผู้ชาย (flat garment cm)",
                "url": "https://www.zara.com/th/en/basic-medium-weight-t-shirt--02-p01887411.html",
            },
            {
                "label_key": "researchZaraMenPantsGarmentSource",
                "label_th": "นำเข้าแล้ว: กางเกงผู้ชาย (flat garment cm)",
                "url": "https://www.zara.com/th/en/relaxed-fit-pleated-trousers-p05070805.html",
            },
            {
                "label_key": "researchZaraWomenShoesGarmentSource",
                "label_th": "นำเข้าแล้ว: รองเท้าผู้หญิง (usable length cm)",
                "url": "https://www.zara.com/th/en/bow-heeled-shoes-p13237810.html",
            },
            {
                "label_key": "researchZaraMenShoesGarmentSource",
                "label_th": "นำเข้าแล้ว: รองเท้าผู้ชาย (usable length cm)",
                "url": "https://www.zara.com/th/en/leather-shoes-p12481820.html",
            },
            {
                "label_key": "researchZaraThSource",
                "label_th": "What's My Size — ไทย",
                "url": "https://www.zara.com/th/en/help-center/MySize",
            },
            {
                "label_key": "researchZaraMySizeSource",
                "label_th": "What's My Size — ทางการ",
                "url": "https://www.zara.com/ww/en/help-center/MySize",
            },
        ],
    },
    "COS": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchCosDetail",
        "sources": [
            {
                "label_key": "researchCosJpApparelSource",
                "label_th": "ตารางไซต์เสื้อผ้า (cm) — ญี่ปุ่น",
                "url": "https://www.cos.com/ja-jp/customer-service/size-guide",
            },
            {
                "label_key": "researchCosThShoesSource",
                "label_th": "ตารางรองเท้าผู้หญิง (cm) — ไทย",
                "url": "https://th.cos.com/th_en/size-guide-see",
            },
            {
                "label_key": "researchCosAeMenShoesSource",
                "label_th": "ตารางรองเท้าผู้ชาย (cm) — UAE",
                "url": "https://ae.cos.com/en/fragments/pdp/size-guide/size-guide-men",
            },
            {
                "label_key": "researchCosUsSource",
                "label_th": "ตารางไซต์ — US",
                "url": "https://www.cos.com/en-us/customer-service/size-guide",
            },
        ],
    },
    "Levi's": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchLevisDetail",
        "sources": [
            {
                "label_key": "researchLevisUsSource",
                "label_th": "ตารางไซต์เสื้อผ้าและกางเกง — US",
                "url": "https://www.levi.com/US/en_US/info/sizeguide",
            },
            {
                "label_key": "researchLevisHelpSource",
                "label_th": "คู่มือไซต์สินค้า — Levi's Help",
                "url": "https://help.levi.com/hc/en-us/articles/360025097092-Levi-s-Product-Size-Guide",
            },
        ],
    },
}

DEFAULT_BRAND_RESEARCH = {
    "status": "pending",
    "status_key": "researchPendingStatus",
    "detail_key": "researchPendingDetail",
    "sources": [],
}

COVERAGE_SLOTS = (
    ("tops", "men", "coverageTopsMen"),
    ("tops", "women", "coverageTopsWomen"),
    ("pants", "men", "coveragePantsMen"),
    ("pants", "women", "coveragePantsWomen"),
    ("dress", "women", "coverageDressWomen"),
    ("shoes", "men", "coverageShoesMen"),
    ("shoes", "women", "coverageShoesWomen"),
)
SLOT_ORDER = {slot[:2]: index for index, slot in enumerate(COVERAGE_SLOTS)}
COVERAGE_SLOT_TOTAL = len(COVERAGE_SLOTS)


def _group_catalog_entries(entries: list[dict]) -> list[dict]:
    grouped: dict[tuple[str, str], dict] = {}
    for entry in entries:
        key = (entry["category"], entry["gender"])
        if key not in grouped:
            grouped[key] = {
                "category": entry["category"],
                "gender": entry["gender"],
                "verified_in_app": entry["verified_in_app"],
                "links": [],
            }
        else:
            grouped[key]["verified_in_app"] = (
                grouped[key]["verified_in_app"] or entry["verified_in_app"]
            )
        grouped[key]["links"].append({"region": entry["region"], "url": entry["url"]})
    return sorted(
        grouped.values(),
        key=lambda item: SLOT_ORDER.get((item["category"], item["gender"]), 99),
    )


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

    brand_coverage = []
    verified_chart_total = 0
    for brand in brands:
        verified_keys = {(source["category"], source["gender"]) for source in chart_sources[brand.id]}
        slots = []
        verified_count = 0
        for category, gender, label_key in COVERAGE_SLOTS:
            verified = (category, gender) in verified_keys
            if verified:
                verified_count += 1
            slots.append({"label_key": label_key, "verified": verified})
        verified_chart_total += len(chart_sources[brand.id])
        brand_coverage.append(
            {
                "brand": brand,
                "slots": slots,
                "verified_count": verified_count,
                "research": brand_research[brand.id],
                "has_sample": brand.id in sample_brand_ids,
            }
        )

    brand_catalog = {}
    brand_catalog_grouped = {}
    official_link_total = 0
    brands_with_import = 0
    for brand in brands:
        verified_keys = {(source["category"], source["gender"]) for source in chart_sources[brand.id]}
        if verified_keys:
            brands_with_import += 1
        catalog_rows = []
        for entry in catalog_entries(brand.name):
            catalog_rows.append(
                {
                    **entry,
                    "verified_in_app": (entry["category"], entry["gender"]) in verified_keys,
                }
            )
        brand_catalog[brand.id] = catalog_rows
        brand_catalog_grouped[brand.id] = _group_catalog_entries(catalog_rows)
        official_link_total += len(catalog_rows)

    coverage_by_brand = {row["brand"].id: row for row in brand_coverage}

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "brands": brands,
            "chart_sources": chart_sources,
            "brand_research": brand_research,
            "brand_coverage": brand_coverage,
            "coverage_slots": COVERAGE_SLOTS,
            "research_counts": research_counts,
            "sample_brand_ids": sample_brand_ids,
            "verified_chart_total": verified_chart_total,
            "brand_catalog": brand_catalog,
            "brand_catalog_grouped": brand_catalog_grouped,
            "coverage_by_brand": coverage_by_brand,
            "coverage_slot_total": COVERAGE_SLOT_TOTAL,
            "brands_with_import": brands_with_import,
            "official_link_total": official_link_total,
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

    gender_rank = case((SizeChart.gender == payload.gender, 2), (SizeChart.gender == "unisex", 1), else_=0)
    allowed_genders = [payload.gender, "unisex"]
    if payload.gender == "unisex":
        allowed_genders.append("men")
    chart = (
        db.query(SizeChart)
        .filter(
            SizeChart.brand_id == payload.brand_id,
            SizeChart.category == payload.category,
            SizeChart.status == "verified",
            SizeChart.gender.in_(allowed_genders),
        )
        .order_by(gender_rank.desc(), SizeChart.priority.desc())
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
