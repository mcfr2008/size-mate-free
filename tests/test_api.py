from fastapi.testclient import TestClient

from app.database import SessionLocal
from app.main import app
from app.models import SizeChart
from app.seed import seed_database


def setup_module():
    db = SessionLocal()
    seed_database(db)
    db.close()


client = TestClient(app)


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "SizeMate" in response.text


def test_home_page_shows_research_progress_separately_from_app_charts():
    response = client.get("/")

    assert response.status_code == 200
    assert 'data-i18n="researchOverviewTitle"' in response.text
    assert "<strong>3</strong>" in response.text
    assert "<strong>5</strong>" in response.text
    assert "<strong>2</strong>" in response.text
    assert "ข้อมูลในระบบยังเป็นตัวอย่างและไม่ใช้แนะนำไซต์" in response.text
    assert 'data-i18n="appDataStatusLabel"' in response.text
    assert "ข้อมูลตัวอย่าง · ไม่ใช้แนะนำไซต์" in response.text
    assert "https://www.nike.com/size-fit/womens-tops-alpha" in response.text
    assert "https://www.newbalance.com/size-guide.html" in response.text
    assert "https://www.asics.com/us/en-us/aligned-size-charts/" in response.text
    assert "ยังไม่มีบันทึกที่ยืนยันตารางจากแหล่งทางการสำหรับแบรนด์นี้" in response.text
    assert response.text.count('class="source-research-result"') == 10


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


def test_recommend_api_does_not_use_sample_chart():
    response = client.post("/api/v1/recommend", json={
        "gender": "men",
        "unit": "cm",
        "measurements": {"height": 175, "chest": 97, "waist": 85},
        "brand_id": 1,
        "category": "tops",
        "fit_preference": "regular",
    })
    assert response.status_code == 404
    assert response.json()["detail"] == "Verified chart not found"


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
