from app.services.recommender import Range, recommend_size


def test_garment_flat_skips_ease():
    rows = [
        {
            "size_label": "S",
            "measures": {"chest": Range(34, 36)},
        }
    ]
    body_top = recommend_size(
        {"chest": 30},
        rows,
        "tops",
        measurement_type="garment",
        measurement_input="body",
        garment_ease_cm=4.0,
    )[0]
    flat_top = recommend_size(
        {"chest": 30},
        rows,
        "tops",
        measurement_type="garment",
        measurement_input="garment_flat",
        garment_ease_cm=4.0,
    )[0]
    assert body_top["size"] == "S"
    assert flat_top["confidence"] < body_top["confidence"]
    assert recommend_size(
        {"chest": 34},
        rows,
        "tops",
        measurement_type="garment",
        measurement_input="garment_flat",
        garment_ease_cm=4.0,
    )[0]["size"] == "S"