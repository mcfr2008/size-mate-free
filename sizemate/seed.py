from datetime import date

from django.db import transaction

from app.official_charts import official_charts
from sizemate.models import Brand, SizeChart, SizeChartRow, SizeConversion, SizeMeasurement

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
    ("MUJI", "JP", "JP nude measurements in cm"),
    ("GU", "JP", "JP nude measurements in cm"),
    ("Gap", "US", "UK chart prints cm beside inches"),
    ("Decathlon", "FR", "US guide states inches; shoes print cm"),
    ("Warrix", "TH", "2024/25 Cheer Jersey garment measurements"),
    ("Nanyang", "TH", "2019 KHYA flip-flops foot-length ranges"),
    ("Lacoste", "FR", "US guide prints cm beside inches"),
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
    "MUJI": "/static/brands/muji.svg",
    "GU": "/static/brands/gu.svg",
    "Gap": "/static/brands/gap.svg",
    "Decathlon": "/static/brands/decathlon.svg",
    "Lacoste": "/static/brands/lacoste.svg",
}


def _retire_replaced_charts(specs, brands) -> None:
    """Draft official charts the importer no longer lists, such as a moved URL."""
    current = {
        (brands[s.brand].pk, s.category, s.gender, s.region, s.source_url)
        for s in specs
        if s.brand in brands
    }
    for chart in SizeChart.objects.filter(source_type="official", status="verified"):
        key = (chart.brand_id, chart.category, chart.gender, chart.region, chart.source_url)
        if key not in current:
            chart.status = "draft"
            chart.save(update_fields=["status"])


def upsert_official_charts() -> None:
    brands = {brand.name: brand for brand in Brand.objects.all()}
    specs = official_charts()
    _retire_replaced_charts(specs, brands)
    for spec in specs:
        brand = brands.get(spec.brand)
        if brand is None:
            continue
        chart = SizeChart.objects.filter(
            brand=brand,
            category=spec.category,
            gender=spec.gender,
            region=spec.region,
            source_url=spec.source_url,
        ).first()
        if chart is None:
            chart = SizeChart.objects.create(
                brand=brand,
                category=spec.category,
                gender=spec.gender,
                region=spec.region,
                measurement_type=spec.measurement_type,
                garment_ease_cm=spec.garment_ease_cm,
                source_type="official",
                source_url=spec.source_url,
                effective_date=date(2026, 12, 11),
                version=1,
                status="verified",
                priority=100,
            )
        else:
            chart.measurement_type = spec.measurement_type
            chart.garment_ease_cm = spec.garment_ease_cm
            chart.source_type = "official"
            chart.status = "verified"
            chart.priority = 100
            chart.effective_date = date(2026, 12, 11)
            chart.save()
            for row in chart.rows.all():
                row.measurements.all().delete()
                row.delete()

        for sort_order, (label, measures) in enumerate(spec.rows):
            row = SizeChartRow.objects.create(
                chart=chart,
                size_label=label,
                sort_order=sort_order,
            )
            for key, low, high in measures:
                SizeMeasurement.objects.create(
                    row=row,
                    measure_key=key,
                    min_value=low,
                    max_value=high,
                )


@transaction.atomic
def seed_database() -> None:
    if Brand.objects.exists():
        existing = {brand.name: brand for brand in Brand.objects.all()}
        for name, region, fit_note in BRAND_NAMES:
            logo = BRAND_LOGOS.get(name)
            brand = existing.get(name)
            if brand is None:
                Brand.objects.create(
                    name=name,
                    origin_region=region,
                    fit_note=fit_note,
                    logo_url=logo,
                )
                continue
            if not brand.logo_url or brand.logo_url.startswith("/static/brands/"):
                if brand.logo_url != logo:
                    brand.logo_url = logo
                    brand.save(update_fields=["logo_url"])
        SizeChart.objects.filter(source_url__contains="example.com").update(
            source_type="sample",
            status="draft",
            priority=0,
        )
        upsert_official_charts()
        return

    for name, region, fit_note in BRAND_NAMES:
        Brand.objects.create(
            name=name,
            origin_region=region,
            fit_note=fit_note,
            logo_url=BRAND_LOGOS.get(name),
        )

    brands = {brand.name: brand for brand in Brand.objects.all()}
    chart_specs = [
        ("tops", "body", "men", [("S", 88, 94), ("M", 94, 100), ("L", 100, 106), ("XL", 106, 112)]),
        ("tops", "body", "women", [("XS", 78, 84), ("S", 84, 90), ("M", 90, 96), ("L", 96, 102)]),
        ("pants", "body", "men", [("S", 72, 78), ("M", 78, 84), ("L", 84, 90), ("XL", 90, 96)]),
        ("dress", "body", "women", [("S", 84, 90), ("M", 90, 96), ("L", 96, 102)]),
    ]

    for brand in brands.values():
        for category, measurement_type, gender, rows in chart_specs:
            chart = SizeChart.objects.create(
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
            for sort_order, (label, low, high) in enumerate(rows):
                row = SizeChartRow.objects.create(
                    chart=chart,
                    size_label=label,
                    sort_order=sort_order,
                )
                key = "waist" if category == "pants" else "chest"
                SizeMeasurement.objects.create(row=row, measure_key=key, min_value=low, max_value=high)
                if category in ("pants", "dress"):
                    SizeMeasurement.objects.create(
                        row=row,
                        measure_key="hip",
                        min_value=low + 8,
                        max_value=high + 8,
                    )

        shoes = SizeChart.objects.create(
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
        for sort_order, cm in enumerate(range(220, 301, 5)):
            row = SizeChartRow.objects.create(
                chart=shoes,
                size_label=str(cm / 10),
                sort_order=sort_order,
            )
            SizeMeasurement.objects.create(
                row=row,
                measure_key="foot_length",
                min_value=cm / 10 - 0.25,
                max_value=cm / 10 + 0.25,
            )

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
        SizeConversion.objects.create(
            category="shoes",
            gender="unisex",
            base_key=values[0],
            us=values[1],
            uk=values[2],
            eu=values[3],
            jp=values[4],
            kr=values[5],
            cn=values[6],
        )

    upsert_official_charts()