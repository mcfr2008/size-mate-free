import io
import json
import struct
import zlib

import pytest
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile

from app.services.ocr_measurements import parse_measurements
from app.services.recommender import Range, recommend_size, sizes_between
from sizemate.models import Brand


@pytest.mark.parametrize("body", ['{"a":' * 100000, '{"brand_id":' + "9" * 5000 + "}"])
def test_hostile_json_is_rejected(client, body):
    response = client.post("/api/v1/recommend", data=body, content_type="application/json")
    assert response.status_code == 422


def test_oversized_image_is_rejected(client):
    pytest.importorskip("PIL")

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 20000, 20000, 8, 0, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(b"\0"))
        + chunk(b"IEND", b"")
    )
    response = client.post("/api/v1/ocr/measurements", {"file": SimpleUploadedFile("a.png", png)})
    assert response.status_code == 422


@pytest.mark.parametrize(
    "region,size", [("KR", "250"), ("CN", "40"), ("JP", "25"), ("EU", "40")]
)
def test_converter_accepts_each_region_unit(client, region, size):
    response = client.get("/api/v1/convert", {"category": "shoes", "from": region, "size": size})
    assert response.status_code == 200


@pytest.mark.parametrize(
    "region,size", [("KR", "25"), ("CN", "250"), ("XX", "9"), ("US", "-100"), ("US", "1e300")]
)
def test_converter_rejects_wrong_unit_region_and_range(client, region, size):
    response = client.get("/api/v1/convert", {"category": "shoes", "from": region, "size": size})
    assert response.status_code == 422


@pytest.mark.parametrize(
    "text,expected",
    [
        ('chest 44"', {"chest": 111.8}),
        ("hips 42″", {"hip": 106.7}),
        ("Hips (in) 42", {"hip": 106.7}),
        ("รอบเอว (นิ้ว) 45", {"waist": 114.3}),
        ("shipping 120", {}),
        ("chip 99", {}),
        ("Chest96", {"chest": 96.0}),
    ],
)
def test_ocr_units_and_whole_words(text, expected):
    assert parse_measurements(text)["measurements_cm"] == expected


@pytest.mark.parametrize("text", ['chest 36" - 38"', "chest 90 cm - 96 cm"])
def test_ocr_range_with_units_is_ambiguous(text):
    assert parse_measurements(text) == {"measurements_cm": {}, "ambiguous": ["chest"]}


def _rows(*spans):
    return [{"size_label": label, "measures": {"chest": Range(low, high)}} for label, low, high in spans]


def test_equal_scores_prefer_the_nearest_middle():
    rows = _rows(("XS", 78, 84), ("S", 80, 88))
    assert recommend_size({"chest": 84}, rows, "tops")[0]["size"] == "S"
    assert recommend_size({"chest": 80.5}, rows, "tops")[0]["size"] == "XS"


def test_value_in_a_gap_is_between_two_sizes():
    rows = _rows(("XXS", 74, 78.74), ("XS", 83.82, 88))
    assert sizes_between({"chest": 81.3}, rows, "XXS", "tops") == ("XXS", "XS")
    assert sizes_between({"chest": 95}, rows, "XS", "tops") is None


@pytest.mark.django_db
@pytest.mark.parametrize("measurements", [{"chest": 9999, "waist": 80}, {"waist": 39}, {"hip": 201}])
def test_impossible_body_girth_is_rejected(client, measurements):
    response = client.post(
        "/api/v1/recommend",
        data=json.dumps(
            {
                "brand_id": Brand.objects.get(name="Nike").id,
                "category": "tops",
                "gender": "men",
                "measurements": measurements,
            }
        ),
        content_type="application/json",
    )
    assert response.status_code == 422
    assert response.json()["detail"] == "Chest, waist and hip must be between 40 and 200 cm"


def test_ocr_is_rate_limited(client):
    cache.clear()
    statuses = [client.post("/api/v1/ocr/measurements").status_code for _ in range(11)]
    cache.clear()
    assert statuses == [422] * 10 + [429]


def test_security_headers(client):
    response = client.get("/api/v1/source")
    assert response["X-Frame-Options"] == "DENY"
    assert "frame-ancestors 'none'" in response["Content-Security-Policy"]


@pytest.mark.django_db
def test_chart_listing_hides_sample_drafts(client):
    brand = Brand.objects.get(name="Nike")
    charts = client.get(f"/api/v1/brands/{brand.id}/charts").json()
    assert charts
    assert {chart["status"] for chart in charts} == {"verified"}
    assert not any("example.com" in chart["source_url"] for chart in charts)
