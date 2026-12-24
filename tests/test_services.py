from app.services.recommender import Range, recommend_size
from app.services.units import to_cm
from app.services.converter import convert_shoe_size


def test_inch_to_cm():
    assert round(to_cm(39.37, "inch"), 1) == 100.0


def test_recommend_returns_confidence():
    chart = [
        {"size_label": "M", "measures": {"chest": Range(92, 98), "waist": Range(78, 84)}},
        {"size_label": "L", "measures": {"chest": Range(98, 104), "waist": Range(84, 90)}},
    ]
    result = recommend_size({"chest": 97, "waist": 85}, chart, "tops")
    assert result[0]["size"] in ("M", "L")
    assert result[0]["confidence"] >= 80


def test_shoe_conversion_uses_realistic_region_sizes():
    converted = convert_shoe_size(250)
    assert converted["US Men"] == "7.5"
    assert converted["US Women"] == "9"
    assert converted["EU"] == "40"
    assert converted["JP/CM"] == "25.0"


def test_nike_shoes_use_printed_foot_length_not_box_size():
    from app.official_charts import official_charts

    rows = {
        chart.gender: {label: measures[0][1] for label, measures in chart.rows}
        for chart in official_charts()
        if chart.brand == "Nike" and chart.category == "shoes"
    }
    assert rows["men"]["US 7"] == 24.61  # 9 11/16 in; the box says 25
    assert rows["men"]["US 4.5"] != rows["men"]["US 5"]
    assert rows["men"]["US 22"] == 37.31
    assert rows["women"]["US 3.5"] == 20.8
    assert "US 17" in rows["women"] and "US 17.5" not in rows["women"]


def test_nike_women_tops_match_the_dress_table():
    from app.official_charts import official_charts

    rows = {
        chart.category: chart.rows
        for chart in official_charts()
        if chart.brand == "Nike" and chart.gender == "women" and chart.category in ("tops", "dress")
    }
    assert rows["tops"] == rows["dress"]
    assert rows["tops"][0][1][0] == ("chest", 69.85, 74.93)  # XXS bust 27.5-29.5 in
