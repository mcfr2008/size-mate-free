from app.brand_source_catalog import catalog_entries

from sizemate.brand_research import (
    BRAND_RESEARCH,
    COVERAGE_SLOTS,
    COVERAGE_SLOT_TOTAL,
    DEFAULT_BRAND_RESEARCH,
    SLOT_ORDER,
)
from sizemate.models import Brand, SizeChart


def group_catalog_entries(entries: list[dict]) -> list[dict]:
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


def build_home_context() -> dict:
    brands = list(Brand.objects.order_by("name"))
    chart_sources = {brand.id: [] for brand in brands}
    brand_research = {
        brand.id: BRAND_RESEARCH.get(brand.name, DEFAULT_BRAND_RESEARCH) for brand in brands
    }
    research_counts = {
        status: sum(item["status"] == status for item in brand_research.values())
        for status in ("partial", "checked", "pending")
    }
    sample_brand_ids: set[int] = set()
    source_type_labels = {
        "official": "sourceOfficial",
        "marketplace": "sourceMarketplace",
        "user_submitted": "sourceUser",
    }

    charts = SizeChart.objects.select_related("brand").order_by("brand_id", "category")
    for chart in charts:
        if chart.source_type == "sample" or "example.com" in chart.source_url:
            sample_brand_ids.add(chart.brand_id)
            continue
        if chart.status != "verified" or not chart.source_url.startswith(("https://", "http://")):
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

    verified_slots = {
        brand_id: {
            (source["category"], gender)
            for source in sources
            for gender in (
                ("men", "women") if source["gender"] == "unisex" else (source["gender"],)
            )
        }
        for brand_id, sources in chart_sources.items()
    }

    brand_coverage = []
    verified_chart_total = 0
    for brand in brands:
        verified_keys = verified_slots[brand.id]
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
        verified_keys = verified_slots[brand.id]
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
        brand_catalog_grouped[brand.id] = group_catalog_entries(catalog_rows)
        official_link_total += len(catalog_rows)

    coverage_by_brand = {row["brand"].id: row for row in brand_coverage}

    return {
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
    }