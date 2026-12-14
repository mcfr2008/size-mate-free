from fastapi.testclient import TestClient

from app.database import SessionLocal
from app.main import app
from app.models import SizeChart
from app.brand_source_catalog import CATALOG_SLOTS, catalog_link_count, catalog_slot_keys
from app.seed import BRAND_NAMES, seed_database


def setup_module():
    db = SessionLocal()
    seed_database(db)
    db.close()


client = TestClient(app)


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


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "SizeMate" in response.text


def test_home_page_shows_research_progress_separately_from_app_charts():
    response = client.get("/")

    assert response.status_code == 200
    assert 'id="data-sources"' in response.text
    assert 'id="data-sources-panel"' in response.text
    assert 'id="data-sources-toggle"' in response.text
    assert 'data-i18n="sourcesLead"' in response.text
    assert "sources-panel" in response.text
    assert 'data-i18n="sourcesTabImported"' in response.text
    assert "sources-slot-list" in response.text
    assert "10/10" in response.text
    assert 'data-i18n="partialSampleNote"' in response.text
    assert "https://www.nike.com/size-fit/womens-tops-alpha" in response.text
    assert "https://www.nike.com/size-fit/mens-tops-alpha" in response.text
    assert "https://www.levi.com/US/en_US/info/sizeguide" in response.text
    assert "https://www.zara.com/th/en/long-satin-dress-p07871061.html" in response.text
    assert "https://www.zara.com/th/en/help-center/MySize" in response.text
    assert 'id="brand-source-filter"' in response.text
    assert 'data-source-filter="imported"' in response.text
    assert 'data-i18n="officialLinksTotal"' in response.text
    assert 'data-i18n="researchZaraDetail"' in response.text
    assert response.text.count("sources-brand-item") == 10


def test_brand_logos_are_served_from_local_assets():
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
    }
    brands = {brand["name"]: brand for brand in response.json()}

    for name, logo_url in expected_logos.items():
        assert brands[name]["logo_url"] == logo_url
        image_response = client.get(logo_url)
        assert image_response.status_code == 200
        expected_content_type = "image/svg+xml" if logo_url.endswith(".svg") else "image/png"
        assert image_response.headers["content-type"] == expected_content_type


def test_home_page_links_only_verified_chart_sources():
    db = SessionLocal()
    chart = db.query(SizeChart).first()
    original = (chart.source_type, chart.source_url, chart.status)
    chart.source_type = "official"
    chart.source_url = "https://brand.test/size-chart"
    chart.status = "verified"
    db.commit()
    db.close()

    try:
        response = client.get("/")
        assert 'href="https://brand.test/size-chart"' in response.text
        assert "example.com" not in response.text
        assert "หมวดอื่นยังเป็นข้อมูลตัวอย่าง และไม่ได้อ้างอิงจากลิงก์ด้านบน" in response.text
    finally:
        db = SessionLocal()
        chart = db.query(SizeChart).first()
        chart.source_type, chart.source_url, chart.status = original
        db.commit()
        db.close()


def _brand_id(name: str) -> int:
    brands = client.get("/api/v1/brands").json()
    return next(brand["id"] for brand in brands if brand["name"] == name)


def test_recommend_api_does_not_use_sample_chart():
    response = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 45, "waist": 85},
        "brand_id": _brand_id("Zara"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = response.json()
    assert "example.com" not in body["chart_source"]["url"]
    assert "basic-medium-weight-t-shirt" in body["chart_source"]["url"]


def test_recommend_zara_women_dress_uses_flat_garment_chart():
    response = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 165, "chest": 30, "waist": 29, "hip": 42},
        "brand_id": _brand_id("Zara"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = response.json()
    assert "long-satin-dress-p07871061" in body["chart_source"]["url"]
    assert body["recommendations"][0]["size"] == "XS"


def test_recommend_zara_men_shoes_uses_product_measurements():
    response = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 26.5},
        "brand_id": _brand_id("Zara"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = response.json()
    assert "leather-shoes-p12481820" in body["chart_source"]["url"]
    assert body["recommendations"][0]["size"] == "EU 41"


def test_recommend_zara_women_tops_uses_flat_garment_chart():
    response = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 165, "chest": 40.5, "waist": 70, "hip": 95},
        "brand_id": _brand_id("Zara"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    body = response.json()
    assert "fitted-cotton-t-shirt-p06145101" in body["chart_source"]["url"]
    assert body["recommendations"][0]["size"] == "S"


def test_recommend_uniqlo_uses_japan_body_chart():
    response = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 97, "waist": 85},
        "brand_id": _brand_id("Uniqlo"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 200
    assert response.json()["chart_source"]["url"] == (
        "https://www.uniqlo.com/jp/ja/size/dimension_men.html"
    )

    uniqlo_shoes = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 25.0},
        "brand_id": _brand_id("Uniqlo"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert uniqlo_shoes.status_code == 200
    assert uniqlo_shoes.json()["chart_source"]["url"] == (
        "https://www.uniqlo.com/jp/ja/size/451108_size.html"
    )

    cos_tops = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"chest": 96, "waist": 84, "hip": 98},
        "brand_id": _brand_id("COS"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert cos_tops.status_code == 200
    assert cos_tops.json()["chart_source"]["url"] == (
        "https://www.cos.com/ja-jp/customer-service/size-guide"
    )

    cos_shoes = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 24.9},
        "brand_id": _brand_id("COS"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert cos_shoes.status_code == 200


def test_recommend_uses_official_chart_for_matching_gender():
    women = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 165, "chest": 85, "waist": 70},
        "brand_id": _brand_id("Nike"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert women.status_code == 200
    body = women.json()
    assert body["recommendations"][0]["size"] == "S"
    assert body["chart_source"]["url"] == "https://www.nike.com/size-fit/womens-tops-alpha"

    men = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 96, "waist": 84},
        "brand_id": _brand_id("Nike"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert men.status_code == 200
    assert men.json()["recommendations"][0]["size"] == "M"
    assert men.json()["chart_source"]["url"] == "https://www.nike.com/size-fit/mens-tops-alpha"

    shoes = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 25},
        "brand_id": _brand_id("Adidas"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    dress = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 88, "waist": 74, "hip": 98},
        "brand_id": _brand_id("Nike"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert dress.status_code == 200
    assert dress.json()["chart_source"]["url"] == "https://www.nike.com/size-fit/womens-skirt-dress"

    puma_shoes = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 27},
        "brand_id": _brand_id("Puma"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert puma_shoes.status_code == 200

    levis_dress = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 90, "waist": 76, "hip": 99},
        "brand_id": _brand_id("Levi's"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert levis_dress.status_code == 200

    levis_shoes = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"foot_length": 27},
        "brand_id": _brand_id("Levi's"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert levis_shoes.status_code == 200

    hm_women_shoes = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 24.3},
        "brand_id": _brand_id("H&M"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert hm_women_shoes.status_code == 200

    asics_tops = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 178, "chest": 100, "waist": 88},
        "brand_id": _brand_id("ASICS"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert asics_tops.status_code == 200

    asics_shoes = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"foot_length": 25.5},
        "brand_id": _brand_id("ASICS"),
        "category": "shoes",
        "fit_preference": "regular",
    })
    assert asics_shoes.status_code == 200

    asics_dress = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"height": 168, "chest": 90, "waist": 74},
        "brand_id": _brand_id("ASICS"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert asics_dress.status_code == 200

    nb_tops = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"chest": 100, "waist": 82},
        "brand_id": _brand_id("New Balance"),
        "category": "tops",
        "fit_preference": "regular",
    })
    assert nb_tops.status_code == 200
    assert nb_tops.json()["chart_source"]["url"] == (
        "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"
    )

    nb_dress = client.post("/api/v1/recommend", json={
        "gender": "women",
        "unit": "cm",
        "measurements": {"chest": 90, "waist": 74, "hip": 100},
        "brand_id": _brand_id("New Balance"),
        "category": "dress",
        "fit_preference": "regular",
    })
    assert nb_dress.status_code == 200

    assert shoes.status_code == 200
    assert shoes.json()["recommendations"][0]["size"] == "US 7.5"
    assert shoes.json()["chart_source"]["url"] == "https://www.adidas.com/us/help/size_charts/men-shoes"


def test_shoe_converter():
    response = client.get("/api/v1/convert", params={
        "category": "shoes",
        "from": "US",
        "size": "9",
        "gender": "men",
    })
    assert response.status_code == 200
    assert response.json()["JP/CM"] == "26.2"


def test_us_shoe_conversion_round_trip():
    response = client.get("/api/v1/convert", params={
        "category": "shoes",
        "from": "US",
        "size": "7.5",
        "gender": "men",
    })
    assert response.status_code == 200
    assert response.json()["JP/CM"] == "25.0"
