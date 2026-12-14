from datetime import date

from sqlalchemy.orm import Session

from app.models import Brand, SizeChart, SizeChartRow, SizeMeasurement, SizeConversion
from app.official_charts import official_charts


BRAND_NAMES = [
    ("Uniqlo", "JP", "sizes may vary by region"),
    ("Nike", "US", "Nike Asia may run narrow"),
    ("Adidas", "DE", "typically runs standard"),
    ("Zara", "ES", "sizes may run small"),
    ("H&M", "SE", "typically runs standard"),
    ("COS", "SE", "generous European fit"),
    ("Levi's", "US", "use waist and hip measurements"),
    ("New Balance", "US", "width varies by model"),
    ("ASICS", "JP", "Asian fit may run narrow"),
    ("Puma", "DE", "typically runs standard"),
]

BRAND_LOGOS = {
    "Uniqlo": "/static/brands/uniqlo.svg",
    "Nike": "/static/brands/nike.svg",
    "Adidas": "/static/brands/adidas.svg",
    "Zara": "/static/brands/zara.svg",
    "H&M": "/static/brands/hm.svg",
    "COS": "/static/brands/cos.png",
    "Levi's": "/static/brands/levis.svg",
    "New Balance": "/static/brands/newbalance.svg",
    "ASICS": "/static/brands/asics.svg",
    "Puma": "/static/brands/puma.svg",
}


def seed_database(db: Session) -> None:
    if db.query(Brand).count():
        for brand in db.query(Brand).all():
            if (
                brand.name in BRAND_LOGOS
                and (not brand.logo_url or brand.logo_url.startswith("/static/brands/"))
            ):
                brand.logo_url = BRAND_LOGOS[brand.name]
        db.query(SizeChart).filter(
            SizeChart.source_url.contains("example.com")
        ).update(
            {
                SizeChart.source_type: "sample",
                SizeChart.status: "draft",
                SizeChart.priority: 0,
            },
            synchronize_session=False,
        )
        db.commit()
        upsert_official_charts(db)
        return

    for name, region, fit_note in BRAND_NAMES:
        db.add(
            Brand(
                name=name,
                origin_region=region,
                fit_note=fit_note,
                logo_url=BRAND_LOGOS[name],
            )
        )
    db.flush()

    brands = {brand.name: brand for brand in db.query(Brand).all()}
    chart_specs = [
        ("tops", "body", "men", [("S", 88, 94), ("M", 94, 100), ("L", 100, 106), ("XL", 106, 112)]),
        ("tops", "body", "women", [("XS", 78, 84), ("S", 84, 90), ("M", 90, 96), ("L", 96, 102)]),
        ("pants", "body", "men", [("S", 72, 78), ("M", 78, 84), ("L", 84, 90), ("XL", 90, 96)]),
        ("dress", "body", "women", [("S", 84, 90), ("M", 90, 96), ("L", 96, 102)]),
    ]

    for brand in brands.values():
        for category, measurement_type, gender, rows in chart_specs:
            chart = SizeChart(
                brand=brand,
                category=category,
                gender=gender,
                region=brand.origin_region,
                measurement_type=measurement_type,
                source_type="sample",
                source_url=f"https://example.com/{brand.name.lower()}/size-chart",
                effective_date=date(2026, 1, 1),
                version=1,
                status="draft",
                priority=0,
            )
            db.add(chart)
            db.flush()
            for sort_order, (label, low, high) in enumerate(rows):
                row = SizeChartRow(
                    size_chart_id=chart.id,
                    size_label=label,
                    sort_order=sort_order,
                )
                db.add(row)
                db.flush()
                key = "waist" if category == "pants" else "chest"
                db.add(SizeMeasurement(row_id=row.id, measure_key=key, min_value=low, max_value=high))
                if category in ("pants", "dress"):
                    db.add(SizeMeasurement(row_id=row.id, measure_key="hip", min_value=low + 8, max_value=high + 8))

        shoes = SizeChart(
            brand=brand,
            category="shoes",
            gender="unisex",
            region=brand.origin_region,
            measurement_type="body",
            source_type="sample",
            source_url=f"https://example.com/{brand.name.lower()}/shoe-size-chart",
            effective_date=date(2026, 1, 1),
            version=1,
            status="draft",
            priority=0,
        )
        db.add(shoes)
        db.flush()
        for sort_order, cm in enumerate(range(220, 301, 5)):
            row = SizeChartRow(size_chart_id=shoes.id, size_label=str(cm / 10), sort_order=sort_order)
            db.add(row)
            db.flush()
            db.add(SizeMeasurement(row_id=row.id, measure_key="foot_length", min_value=cm / 10 - 0.25, max_value=cm / 10 + 0.25))

    shoe_sizes = [
        (220, "6", "5", "35", "22", "35", "220"),
        (230, "7", "6", "36", "23", "36", "230"),
        (240, "8", "7", "38", "24", "38", "240"),
        (250, "9", "8", "39", "25", "39", "250"),
        (260, "10", "9", "41", "26", "41", "260"),
        (270, "11", "10", "42", "27", "42", "270"),
        (280, "12", "11", "44", "28", "44", "280"),
        (290, "13", "12", "45", "29", "45", "290"),
    ]
    for values in shoe_sizes:
        db.add(SizeConversion(category="shoes", gender="unisex", base_key=values[0], us=values[1], uk=values[2], eu=values[3], jp=values[4], kr=values[5], cn=values[6]))

    db.commit()
    upsert_official_charts(db)


def upsert_official_charts(db: Session) -> None:
    brands = {brand.name: brand for brand in db.query(Brand).all()}
    for spec in official_charts():
        brand = brands.get(spec.brand)
        if brand is None:
            continue
        chart = (
            db.query(SizeChart)
            .filter(
                SizeChart.brand_id == brand.id,
                SizeChart.category == spec.category,
                SizeChart.gender == spec.gender,
                SizeChart.region == spec.region,
                SizeChart.source_url == spec.source_url,
            )
            .first()
        )
        if chart is None:
            chart = SizeChart(
                brand=brand,
                category=spec.category,
                gender=spec.gender,
                region=spec.region,
                measurement_type=spec.measurement_type,
                source_type="official",
                source_url=spec.source_url,
                effective_date=date(2026, 12, 11),
                version=1,
                status="verified",
                priority=100,
            )
            db.add(chart)
            db.flush()
        else:
            chart.measurement_type = spec.measurement_type
            chart.source_type = "official"
            chart.status = "verified"
            chart.priority = 100
            chart.effective_date = date(2026, 12, 11)
            existing_rows = db.query(SizeChartRow).filter(SizeChartRow.size_chart_id == chart.id).all()
            for row in existing_rows:
                db.query(SizeMeasurement).filter(SizeMeasurement.row_id == row.id).delete()
                db.delete(row)
            db.flush()

        for sort_order, (label, measures) in enumerate(spec.rows):
            row = SizeChartRow(size_chart_id=chart.id, size_label=label, sort_order=sort_order)
            db.add(row)
            db.flush()
            for key, low, high in measures:
                db.add(SizeMeasurement(row_id=row.id, measure_key=key, min_value=low, max_value=high))
    db.commit()
