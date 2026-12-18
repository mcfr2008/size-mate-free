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

def test_unstated_ease_is_not_filled_in():
    rows = [{"size_label": "S", "measures": {"chest": Range(44, 44)}}]
    top = recommend_size(
        {"chest": 40},
        rows,
        "tops",
        measurement_type="garment",
        measurement_input="body",
    )[0]
    assert top["confidence"] < 100


def test_equal_scores_prefer_more_measurements():
    rows = [
        {"size_label": "S", "measures": {"chest": Range(90, 94)}},
        {"size_label": "M", "measures": {"chest": Range(94, 98), "waist": Range(80, 85)}},
    ]
    results = recommend_size({"chest": 94, "waist": 82}, rows, "tops")
    assert [item["size"] for item in results] == ["M", "S"]
