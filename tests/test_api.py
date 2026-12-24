import json
import mimetypes
from datetime import date

import pytest
from django.contrib.staticfiles import finders
from django.test import Client

from app.brand_source_catalog import CATALOG_SLOTS, catalog_link_count, catalog_slot_keys
from app.seed import BRAND_NAMES
from sizemate.models import Brand, SizeChart, SizeChartRow, SizeMeasurement


pytestmark = pytest.mark.django_db


def _text(response) -> str:
    return response.content.decode()


def _json(response):
    return json.loads(response.content)


def _post_json(client, path: str, payload: dict):
    return client.post(path, data=json.dumps(payload), content_type="application/json")


def test_home_template_tolerates_missing_catalog_context():
    from jinja2 import Environment, FileSystemLoader

    env = Environment(loader=FileSystemLoader("app/templates"))
    template = env.get_template("index.html")

    class Brand:
        id = 1
        name = "Nike"

    html = template.render(
        brands=[Brand()],
        chart_sources={1: []},
        brand_research={
            1: {
                "status": "partial",
                "status_key": "researchPartialStatus",
                "detail_key": "researchNikeDetail",
                "sources": [],
            }
        },
        brand_coverage=[],
        coverage_by_brand={
            1: {
                "brand": Brand(),
                "slots": [],
                "verified_count": 0,
                "research": {
                    "status": "partial",
                    "status_key": "researchPartialStatus",
                    "detail_key": "researchNikeDetail",
                    "sources": [],
                },
                "has_sample": False,
            }
        },
        coverage_slots=[],
        coverage_slot_total=7,
        research_counts={"partial": 1, "checked": 0, "pending": 0},
        sample_brand_ids=set(),
        verified_chart_total=0,
        official_link_total=0,
        brands_with_import=0,
        brand_catalog_grouped={1: []},
    )

    assert "แหล่งอ้างอิงข้อมูล" in html


def test_every_brand_has_minimum_official_catalog_links():
    for name, _, _ in BRAND_NAMES:
        assert catalog_link_count(name) >= 7, name


def test_every_brand_covers_all_catalog_slots():
    required = set(CATALOG_SLOTS)
    for name, _, _ in BRAND_NAMES:
        assert catalog_slot_keys(name) == required, name


def test_new_brand_charts_keep_published_centimetres():
    from app.official_charts import official_charts

    charts = {(chart.brand, chart.category, chart.gender): chart for chart in official_charts()}
    gap_medium = next(row for row in charts[("Gap", "tops", "men")].rows if row[0] == "M")
    muji_medium = next(row for row in charts[("MUJI", "tops", "men")].rows if row[0] == "M")
    gu_pants = next(row for row in charts[("GU", "pants", "men")].rows if row[0] == "M")
    assert ("chest", 99, 104) in gap_medium[1]
    assert ("chest", 88, 96) in muji_medium[1]
    assert ("waist", 76, 81) in gu_pants[1]
    from app.official_charts import _inches

    decathlon_medium = next(row for row in charts[("Decathlon", "tops", "men")].rows if row[0] == "M")
    decathlon_shoe = next(row for row in charts[("Decathlon", "shoes", "men")].rows if row[0] == "EU 40")
    lacoste_small = next(row for row in charts[("Lacoste", "tops", "men")].rows if row[0] == "S")
    assert ("chest", *_inches(36.2, 37.4)) in decathlon_medium[1]
    assert ("foot_length", 25.5, 25.5) in decathlon_shoe[1]
    assert ("chest", 90, 93) in lacoste_small[1]


def test_source_notice_names_the_author_and_repository(client):
    response = client.get("/api/v1/source")
    body = _json(response)
    assert response.status_code == 200
    assert body["author"] == "Kitipong Janpeng"
    assert body["repository"] == "https://github.com/mcfr2008/size-mate-free"
    assert body["ui_template"]["name"] == "Tabler"
    page = _text(client.get("/"))
    assert "Kitipong Janpeng" in page
    assert "https://github.com/mcfr2008/size-mate-free" in page
    assert "https://github.com/tabler/tabler" in page
    assert "Copyright (c) 2026 Kitipong Janpeng" in open("LICENSE", encoding="utf-8").read()
    assert "Canonical source: https://github.com/mcfr2008/size-mate-free" in open("NOTICE", encoding="utf-8").read()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "SizeMate" in _text(response)


def test_home_page_shows_research_progress_separately_from_app_charts(client):
    response = client.get("/")

    assert response.status_code == 200
    assert 'id="data-sources"' in _text(response)
    assert 'id="data-sources-panel"' in _text(response)
    assert 'id="data-sources-toggle"' in _text(response)
    assert 'data-i18n="sourcesLead"' in _text(response)
    assert "sources-panel" in _text(response)
    assert 'data-i18n="sourcesTabImported"' in _text(response)
    assert "sources-slot-list" in _text(response)
    assert f"{len(BRAND_NAMES)}/{len(BRAND_NAMES)}" in _text(response)
    assert 'data-i18n="partialSampleNote"' in _text(response)
    assert "https://www.nike.com/size-fit/womens-tops-alpha" in _text(response)
    assert "https://www.nike.com/size-fit/mens_tops_alpha" in _text(response)
    assert "https://www.levi.com/US/en_US/info/sizeguide" in _text(response)
    assert "https://www.zara.com/th/en/long-satin-dress-p07871061.html" in _text(response)
    assert "https://www.zara.com/th/en/help-center/MySize" in _text(response)
    assert 'id="brand-source-filter"' in _text(response)
    assert 'data-source-filter="imported"' in _text(response)
    assert 'data-i18n="officialLinksTotal"' in _text(response)
    assert 'data-i18n="researchZaraDetail"' in _text(response)
    assert _text(response).count("sources-brand-item") == len(BRAND_NAMES)


def test_brand_logos_are_served_from_local_assets(client):
    response = client.get("/api/v1/brands")
    assert response.status_code == 200
    expected_logos = {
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
    brands = {brand["name"]: brand for brand in _json(response)}

    for name, logo_url in expected_logos.items():
        assert brands[name]["logo_url"] == logo_url
        rel_path = logo_url.removeprefix("/static/")
        found = finders.find(rel_path)
        assert found, rel_path
        guessed, _ = mimetypes.guess_type(found)
        expected_content_type = "image/svg+xml" if logo_url.endswith(".svg") else "image/png"
        assert guessed == expected_content_type


def test_home_page_links_only_verified_chart_sources(client):
    chart = SizeChart.objects.first()
    original = (chart.source_type, chart.source_url, chart.status)
    chart.source_type = "official"
    chart.source_url = "https://brand.test/size-chart"
    chart.status = "verified"
    chart.save()

    try:
        response = client.get("/")
        assert 'href="https://brand.test/size-chart"' in response.content.decode()
        assert "example.com" not in response.content.decode()
        assert "หมวดอื่นยังเป็นข้อมูลตัวอย่าง และไม่ได้อ้างอิงจากลิงก์ด้านบน" in response.content.decode()
    finally:
        chart = SizeChart.objects.get(pk=chart.pk)
        chart.source_type, chart.source_url, chart.status = original
        chart.save()


def _brand_id(client, name: str) -> int:
    brands = _json(client.get("/api/v1/brands"))
    return next(brand["id"] for brand in brands if brand["name"] == name)


def test_measurement_guide_svg_assets_exist():
    for name in (
        "body-measures-cc.svg",
        "foot-mondopoint.svg",
        "garment-flat.svg",
        "shoesize-chart-en.svg",
    ):
        path = finders.find(f"measure-guides/{name}")
        assert path is not None, name


def test_measurement_guide_api_zara_garment(client):
    zara_id = _brand_id(client, "Zara")
    response = client.get(
        f"/api/v1/brands/{zara_id}/measurement-guide",
        {"category": "dress", "gender": "women"},
    )
    assert response.status_code == 200
    body = _json(response)
    assert body["guide_id"] == "garment_zara"
    assert body["measurement_type"] == "garment"
    assert body["allows_garment_input"] is True
    assert body["garment_ease_cm"] == 4.0
    assert body["source_url"].startswith("http")


def test_measurement_guide_zara_shoes_garment_input(client):
    zara_id = _brand_id(client, "Zara")
    response = client.get(
        f"/api/v1/brands/{zara_id}/measurement-guide",
        {"category": "shoes", "gender": "men"},
    )
    body = _json(response)
    assert response.status_code == 200
    assert body["allows_garment_input"] is True
    assert body["guide_id"] == "foot_zara"


def test_measurement_guide_zara_pants_ease(client):
    zara_id = _brand_id(client, "Zara")
    response = client.get(
        f"/api/v1/brands/{zara_id}/measurement-guide",
        {"category": "pants", "gender": "women"},
    )
    assert response.status_code == 200
    assert _json(response)["garment_ease_cm"] == 3.0


def test_measurement_guide_api_nike_women_bust(client):
    nike_id = _brand_id(client, "Nike")
    response = client.get(
        f"/api/v1/brands/{nike_id}/measurement-guide",
        {"category": "tops", "gender": "women"},
    )
    assert response.status_code == 200
    body = _json(response)
    assert body["guide_id"] == "body_nike_women"
    assert body["field_labels"]["chest"] == "bustLabel"
    assert "womens-tops-alpha" in body["how_to_measure_url"]


def test_measurement_guide_api_uniqlo_measure_page(client):
    uniqlo_id = _brand_id(client, "Uniqlo")
    response = client.get(
        f"/api/v1/brands/{uniqlo_id}/measurement-guide",
        {"category": "tops", "gender": "men"},
    )
    assert response.status_code == 200
    body = _json(response)
    assert "uniqlo.com" in body["how_to_measure_url"]
    assert "measurement" in body["how_to_measure_url"]


def test_measurement_guide_without_verified_chart_still_returns_guide(client):
    nike_id = _brand_id(client, "Nike")
    response = client.get(
        f"/api/v1/brands/{nike_id}/measurement-guide",
        {"category": "dress", "gender": "kids"},
    )
    assert response.status_code == 200
    body = _json(response)
    assert body["chart_available"] is False
    assert body["source_url"] is None
    assert body["guide_id"]
    assert body["how_to_measure_url"]


def test_known_fit_maps_a_worn_size_onto_another_brand(client):
    uniqlo_id = _brand_id(client, "Uniqlo")
    nike_id = _brand_id(client, "Nike")
    sizes = _json(client.get(f"/api/v1/brands/{uniqlo_id}/sizes", {"category": "tops", "gender": "men"}))
    assert sizes["chart_available"] is True
    assert sizes["sizes"]
    worn = sizes["sizes"][0]
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {},
        "brand_id": nike_id,
        "category": "tops",
        "fit_preference": "regular",
        "known_fit": {"brand_id": uniqlo_id, "size_label": worn},
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["brand"] == "Nike"
    assert body["known_fit"]["brand"] == "Uniqlo"
    assert body["known_fit"]["size"] == worn
    assert body["recommendations"][0]["size"] != "Unknown"


def test_known_fit_explains_why_uniqlo_medium_maps_to_nike_small(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {},
        "brand_id": _brand_id(client, "Nike"),
        "category": "tops",
        "fit_preference": "regular",
        "known_fit": {"brand_id": _brand_id(client, "Uniqlo"), "size_label": "M"},
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["recommendations"][0]["size"] == "S"
    chest = next(item for item in body["known_fit"]["comparison"] if item["key"] == "chest")
    assert chest["worn"] == {"min": 88.0, "max": 96.0}
    assert chest["suggested"]["max"] < chest["worn"]["max"]


def test_known_fit_rejects_a_size_that_is_not_on_the_chart(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {},
        "brand_id": _brand_id(client, "Nike"),
        "category": "tops",
        "fit_preference": "regular",
        "known_fit": {"brand_id": _brand_id(client, "Uniqlo"), "size_label": "not-a-size"},
    })
    assert response.status_code == 404
    assert _json(response)["detail"] == "Known size not found"


def test_recommend_api_does_not_use_sample_chart(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 45, "waist": 85},
        "brand_id": _brand_id(client, "Zara"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = _json(response)
    assert "example.com" not in body["chart_source"]["url"]
    assert "basic-medium-weight-t-shirt" in body["chart_source"]["url"]


def test_recommend_zara_garment_flat_skips_ease(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 34, "waist": 33, "hip": 46},
        "brand_id": _brand_id(client, "Zara"),
        "category": "dress",
        "fit_preference": "regular",
        "measurement_input": "garment_flat",
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["chart_source"]["measurement_input"] == "garment_flat"
    assert body["recommendations"][0]["size"] == "XS"


def test_recommend_zara_women_dress_uses_flat_garment_chart(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 165, "chest": 30, "waist": 29, "hip": 42},
        "brand_id": _brand_id(client, "Zara"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = _json(response)
    assert "long-satin-dress-p07871061" in body["chart_source"]["url"]
    assert body["chart_source"]["measurement_type"] == "garment"
    assert body["chart_source"]["ease_stated"] is True
    assert body["chart_source"]["garment_ease_cm"] == 4.0
    assert body["recommendations"][0]["size"] == "XS"


def test_recommend_zara_men_shoes_uses_product_measurements(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 26.5},
        "brand_id": _brand_id(client, "Zara"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = _json(response)
    assert "leather-shoes-p12481820" in body["chart_source"]["url"]
    assert body["chart_source"]["ease_stated"] is False
    assert body["chart_source"]["garment_ease_cm"] is None
    assert body["recommendations"][0]["size"] == "EU 41"


def test_recommend_zara_women_tops_uses_flat_garment_chart(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 165, "chest": 40.5, "waist": 70, "hip": 95},
        "brand_id": _brand_id(client, "Zara"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = _json(response)
    assert "fitted-cotton-t-shirt-p06145101" in body["chart_source"]["url"]
    assert body["recommendations"][0]["size"] == "S"


def test_recommend_uniqlo_uses_japan_body_chart(client):
    response = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 97, "waist": 85},
        "brand_id": _brand_id(client, "Uniqlo"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    assert _json(response)["chart_source"]["url"] == (
        "https://www.uniqlo.com/jp/ja/size/dimension_men.html"
    )

    uniqlo_shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 25.0},
        "brand_id": _brand_id(client, "Uniqlo"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert uniqlo_shoes.status_code == 200
    assert _json(uniqlo_shoes)["chart_source"]["url"] == (
        "https://www.uniqlo.com/jp/ja/size/451108_size.html"
    )

    cos_tops = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"chest": 96, "waist": 84, "hip": 98},
        "brand_id": _brand_id(client, "COS"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert cos_tops.status_code == 200
    assert _json(cos_tops)["chart_source"]["url"] == (
        "https://www.cos.com/ja-jp/customer-service/size-guide"
    )

    cos_shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 24.9},
        "brand_id": _brand_id(client, "COS"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert cos_shoes.status_code == 200


def test_recommend_uses_official_chart_for_matching_gender(client):
    women = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 165, "chest": 85, "waist": 70},
        "brand_id": _brand_id(client, "Nike"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert women.status_code == 200
    body = _json(women)
    assert body["recommendations"][0]["size"] == "S"
    assert body["chart_source"]["url"] == "https://www.nike.com/size-fit/womens-tops-alpha"

    men = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 96, "waist": 84},
        "brand_id": _brand_id(client, "Nike"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert men.status_code == 200
    assert _json(men)["recommendations"][0]["size"] == "M"
    assert _json(men)["chart_source"]["url"] == "https://www.nike.com/size-fit/mens_tops_alpha"

    shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 25},
        "brand_id": _brand_id(client, "Adidas"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    dress = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 88, "waist": 74, "hip": 98},
        "brand_id": _brand_id(client, "Nike"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert dress.status_code == 200
    assert _json(dress)["chart_source"]["url"] == "https://www.nike.com/size-fit/womens-skirt-dress"

    puma_shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 27},
        "brand_id": _brand_id(client, "Puma"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert puma_shoes.status_code == 200

    levis_dress = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 90, "waist": 76, "hip": 99},
        "brand_id": _brand_id(client, "Levi's"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert levis_dress.status_code == 200

    levis_shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 27},
        "brand_id": _brand_id(client, "Levi's"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert levis_shoes.status_code == 200

    hm_women_shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 24.3},
        "brand_id": _brand_id(client, "H&M"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert hm_women_shoes.status_code == 200

    asics_tops = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 178, "chest": 100, "waist": 88},
        "brand_id": _brand_id(client, "ASICS"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert asics_tops.status_code == 200

    asics_shoes = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 25.5},
        "brand_id": _brand_id(client, "ASICS"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert asics_shoes.status_code == 200

    asics_dress = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 168, "chest": 90, "waist": 74},
        "brand_id": _brand_id(client, "ASICS"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert asics_dress.status_code == 200

    nb_tops = _post_json(client, "/api/v1/recommend", {
        "gender": "men",
        "unit": "cm",
        "measurements": {"chest": 100, "waist": 82},
        "brand_id": _brand_id(client, "New Balance"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert nb_tops.status_code == 200
    assert _json(nb_tops)["chart_source"]["url"] == (
        "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"
    )

    nb_dress = _post_json(client, "/api/v1/recommend", {
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 90, "waist": 74, "hip": 100},
        "brand_id": _brand_id(client, "New Balance"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert nb_dress.status_code == 200

    assert shoes.status_code == 200
    assert _json(shoes)["recommendations"][0]["size"] == "US 7.5"
    assert _json(shoes)["chart_source"]["url"] == "https://www.adidas.com/us/help/size_charts/men-shoes"


def test_shoe_converter(client):
    response = client.get(
        "/api/v1/convert?category=shoes&from=US&size=9&gender=men"
    )
    assert response.status_code == 200
    assert _json(response)["JP/CM"] == "26.2"


def test_us_shoe_conversion_round_trip(client):
    response = client.get(
        "/api/v1/convert?category=shoes&from=US&size=7.5&gender=men"
    )
    assert response.status_code == 200
    assert _json(response)["JP/CM"] == "25.0"


@pytest.mark.parametrize("invalid", [
    {"unit": "feet"},
    {"gender": "typo"},
    {"category": []},
    {"fit_preference": "typo"},
    {"measurement_input": []},
    {"measurements": []},
    {"measurements": {"chest": "90"}},
    {"measurements": {"chest": True}},
    {"measurements": {"chest": -1}},
    {"measurements": {"chest": float("nan")}},
    {"measurements": {"chest": float("inf")}},
    {"known_fit": {}},
    {"known_fit": ["M"]},
    {"known_fit": {"brand_id": 1}},
])
def test_recommend_rejects_invalid_input(client, invalid):
    payload = {
        "brand_id": _brand_id(client, "Nike"),
        "category": "tops",
        "gender": "men",
        "measurements": {"chest": 90},
        **invalid,
    }
    assert _post_json(client, "/api/v1/recommend", payload).status_code == 422


@pytest.mark.parametrize(("measurements", "reason"), [
    ({"height": 170}, "insufficient_measurements"),
    ({"chest": 199}, "outside_chart"),
])
def test_no_match_does_not_suggest_first_size(client, measurements, reason):
    response = _post_json(client, "/api/v1/recommend", {
        "brand_id": _brand_id(client, "Nike"),
        "gender": "men",
        "category": "tops",
        "measurements": measurements,
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["no_match_reason"] == reason
    assert [item["size"] for item in body["recommendations"]] == ["Unknown"]


@pytest.mark.parametrize("name,gender,cm,size,source", [
    ("GU", "men", 27, "US 9", "gu-global.com/us/en/products/E360224"),
    ("GU", "women", 24.5, "US 7.5", "gu-global.com/us/en/products/E360846"),
    ("Gap", "men", 28.5, "Gap 11", "gap.co.jp/"),
    ("Gap", "women", 25, "Gap 8", "gap.co.jp/"),
    ("MUJI", "men", 26.5, "US 8.5", "muji.us/"),
    ("MUJI", "women", 26.5, "US 9.5", "muji.us/"),
])
def test_official_shoe_sizes(client, name, gender, cm, size, source):
    response = _post_json(client, "/api/v1/recommend", {
        "brand_id": _brand_id(client, name), "category": "shoes", "gender": gender,
        "measurements": {"foot_length": cm},
    })
    assert response.status_code == 200
    body = _json(response)
    assert source in body["chart_source"]["url"]
    assert body["recommendations"][0]["size"] == size
    assert body["recommendations"][0]["confidence"] == 100


@pytest.mark.parametrize("size", ["nan", "inf", "1e308"])
def test_convert_rejects_nonfinite_size(client, size):
    response = client.get("/api/v1/convert", {"category": "shoes", "size": size})
    assert response.status_code == 422


def test_feedback_endpoint_is_removed(client):
    response = client.post(
        "/api/v1/feedback",
        data='{"fit_result": "fits"}',
        content_type="application/json",
    )
    assert response.status_code == 404


@pytest.mark.parametrize("category", ["tops", "pants", "dress", ""])
def test_non_shoe_conversion_is_refused(client, category):
    response = client.get("/api/v1/convert", {"category": category, "from": "US", "size": "M"})
    assert response.status_code == 422
    assert _json(response)["detail"] == "Size conversion is only available for shoes"
    assert "Approx." not in response.content.decode()


def test_chart_import_is_closed(client):
    before = SizeChart.objects.count()
    response = client.post(
        "/api/v1/admin/charts/import",
        data=b"brand,category,gender,size,measure_key,min_value,max_value\n",
        content_type="text/csv",
    )
    assert response.status_code == 404
    assert SizeChart.objects.count() == before


@pytest.mark.parametrize("gender", ["men", "women", "unisex"])
@pytest.mark.parametrize("brand,category,measurements,best,measurement_type,model", [
    ("Warrix", "tops", {"chest": 97}, "L", "garment", "WA-243FBATH53"),
    ("Nanyang", "shoes", {"foot_length": 24}, "M", "body", "KHYA"),
])
def test_thai_model_charts(client, gender, brand, category, measurements, best, measurement_type, model):
    response = _post_json(client, "/api/v1/recommend", {
        "brand_id": _brand_id(client, brand), "category": category, "gender": gender,
        "measurements": measurements,
    })
    assert response.status_code == 200
    body = _json(response)
    if brand == "Warrix":
        assert body["note_key"] == "easeNotStated"
        assert body["chart_source"]["ease_stated"] is False
        assert body["recommendations"][0]["size"] == "Unknown"
        published = {item["size"]: item["measures"]["chest"] for item in body["published_sizes"]}
        assert published["L"] == {"min": 101.6, "max": 101.6}
    else:
        assert body["recommendations"][0]["size"] == best
    assert body["chart_source"]["region"] == "TH"
    assert body["chart_source"]["measurement_type"] == measurement_type
    assert model in body["chart_source"]["model"]


def _garment_chart_without_ease():
    brand = Brand.objects.create(name="Flat Only", origin_region="TH", logo_url="")
    chart = SizeChart.objects.create(
        brand=brand,
        category="tops",
        gender="women",
        region="TH",
        source_type="official",
        source_url="https://example.com/flat-only",
        effective_date=date(2026, 1, 1),
        measurement_type="garment",
        garment_ease_cm=0,
        status="verified",
    )
    row = SizeChartRow.objects.create(chart=chart, size_label="S", sort_order=1)
    SizeMeasurement.objects.create(row=row, measure_key="chest", min_value=44, max_value=44)
    return brand


def test_body_input_does_not_invent_ease(client):
    brand = _garment_chart_without_ease()
    response = _post_json(client, "/api/v1/recommend", {
        "brand_id": brand.id,
        "category": "tops",
        "gender": "women",
        "measurements": {"chest": 40},
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["note_key"] == "easeNotStated"
    assert body["published_from"] == "target"
    assert body["chart_source"]["ease_stated"] is False
    assert body["chart_source"]["garment_ease_cm"] is None
    assert body["recommendations"] == [{"size": "Unknown", "confidence": 0.0, "coverage": 0.0}]
    assert body["published_sizes"][0]["measures"]["chest"] == {"min": 44.0, "max": 44.0}
    assert "other_sizes" not in body


def test_known_fit_does_not_estimate_body_without_stated_ease(client):
    worn = _garment_chart_without_ease()
    response = _post_json(client, "/api/v1/recommend", {
        "brand_id": _brand_id(client, "Nike"),
        "category": "tops",
        "gender": "women",
        "known_fit": {"brand_id": worn.id, "size_label": "S"},
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["published_from"] == "worn"
    assert body["brand"] == "Flat Only"
    assert body["known_fit"] == {"brand": "Flat Only", "size": "S"}
    assert "comparison" not in body["known_fit"]
    assert body["recommendations"][0]["size"] == "Unknown"
    assert body["published_sizes"][0]["measures"]["chest"] == {"min": 44.0, "max": 44.0}


def test_garment_flat_still_matches_when_ease_is_unstated(client):
    brand = _garment_chart_without_ease()
    response = _post_json(client, "/api/v1/recommend", {
        "brand_id": brand.id,
        "category": "tops",
        "gender": "women",
        "measurement_input": "garment_flat",
        "measurements": {"chest": 44},
    })
    assert response.status_code == 200
    body = _json(response)
    assert body["recommendations"][0]["size"] == "S"
    assert body["published_sizes"][0]["measures"]["chest"] == {"min": 44.0, "max": 44.0}
    assert body["printed_edges"] == [
        {"key": "chest", "position": "exact", "ease_cm": 0.0, "fit_shift_cm": 0.0}
    ]


def test_seed_retires_a_chart_whose_source_url_moved(client):
    from sizemate.seed import seed_database

    current = SizeChart.objects.get(brand__name="Nike", category="tops", gender="men", status="verified")
    old = SizeChart.objects.create(
        brand=current.brand,
        category="tops",
        gender="men",
        region="US",
        measurement_type="body",
        source_type="official",
        source_url="https://www.nike.com/size-fit/mens-tops-alpha",
        effective_date=current.effective_date,
        status="verified",
        priority=100,
    )
    seed_database()
    old.refresh_from_db()
    assert old.status == "draft"
    assert SizeChart.objects.get(pk=current.pk).status == "verified"
