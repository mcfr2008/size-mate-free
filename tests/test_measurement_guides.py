import pytest

from app.measurement_guides import resolve_how_to_measure_url, resolve_measurement_guide


@pytest.mark.parametrize(
    ("brand", "category", "gender", "measurement_type", "guide_id", "chest_key"),
    [
        ("Zara", "dress", "women", "garment", "garment_zara", "chestWomenLabel"),
        ("Nike", "tops", "women", "body", "body_nike_women", "bustLabel"),
        ("Levi's", "pants", "men", "body", "body_levis_pants", "chestLabel"),
        ("Nike", "shoes", "unisex", "body", "foot_nike", None),
        ("Zara", "shoes", "men", "garment", "foot_zara", None),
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


def test_resolve_how_to_measure_url_nike_women_tops():
    url = resolve_how_to_measure_url(
        brand_name="Nike", category="tops", gender="women"
    )
    assert "womens-tops-alpha" in url

def test_nike_slot_without_its_own_page_links_the_same_category():
    from app.measurement_guides import resolve_how_to_measure_url

    url = resolve_how_to_measure_url(brand_name="Nike", category="dress", gender="men")
    assert url == "https://www.nike.com/size-fit/womens-skirt-dress"
