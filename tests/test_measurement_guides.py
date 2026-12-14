import pytest

from app.measurement_guides import resolve_measurement_guide


@pytest.mark.parametrize(
    ("brand", "category", "gender", "measurement_type", "guide_id", "chest_key"),
    [
        ("Zara", "dress", "women", "garment", "garment_zara", "chestWomenLabel"),
        ("Nike", "tops", "women", "body", "body_nike_women", "bustLabel"),
        ("Levi's", "pants", "men", "body", "body_levis_pants", "chestLabel"),
        ("Nike", "shoes", "unisex", "body", "foot_nike", None),
    ],
)
def test_resolve_measurement_guide(brand, category, gender, measurement_type, guide_id, chest_key):
    meta = resolve_measurement_guide(
        brand_name=brand,
        category=category,
        gender=gender,
        measurement_type=measurement_type,
    )
    assert meta.guide_id == guide_id
    if chest_key:
        assert meta.field_labels.get("chest") == chest_key
    else:
        assert "chest" not in meta.field_labels