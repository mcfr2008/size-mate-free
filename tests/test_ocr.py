import shutil
from io import BytesIO

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image, ImageDraw

from app.services.ocr_measurements import parse_measurements


def test_parse_keeps_one_labelled_value_and_drops_a_range():
    parsed = parse_measurements("Chest 96 cm\nWaist 80-84 cm\nHip 98 cm")
    assert parsed["measurements_cm"] == {"chest": 96.0, "hip": 98.0}
    assert parsed["ambiguous"] == ["waist"]


def test_parse_drops_a_label_that_appears_twice():
    parsed = parse_measurements("Chest 90 cm\nChest 100 cm")
    assert "chest" not in parsed["measurements_cm"]
    assert parsed["ambiguous"] == ["chest"]


def test_parse_converts_inches_and_thai_labels():
    parsed = parse_measurements("รอบอก 38 นิ้ว\nความยาวเท้า 26.5 cm")
    assert parsed["measurements_cm"]["chest"] == 96.5
    assert parsed["measurements_cm"]["foot_length"] == 26.5


def test_ocr_endpoint_uses_only_parsed_numbers(client, monkeypatch):
    monkeypatch.setattr(
        "sizemate.views.read_image_text",
        lambda content: "Chest 96 cm\nWaist 80-84",
    )
    upload = SimpleUploadedFile("tag.png", b"not-checked", content_type="image/png")
    response = client.post("/api/v1/ocr/measurements", data={"file": upload})
    assert response.status_code == 200
    body = response.json()
    assert body["measurements_cm"] == {"chest": 96.0}
    assert body["ambiguous"] == ["waist"]


def test_ocr_endpoint_rejects_a_missing_file(client):
    response = client.post("/api/v1/ocr/measurements")
    assert response.status_code == 422


@pytest.mark.skipif(shutil.which("tesseract") is None, reason="tesseract is not installed")
def test_ocr_reads_a_printed_label(client):
    image = Image.new("RGB", (640, 140), "white")
    drawing = ImageDraw.Draw(image)
    drawing.text((24, 40), "Chest 96 cm", fill="black")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    upload = SimpleUploadedFile("chest.png", buffer.getvalue(), content_type="image/png")
    response = client.post("/api/v1/ocr/measurements", data={"file": upload})
    assert response.status_code == 200
    assert response.json()["measurements_cm"].get("chest") == 96.0
