BODY_SKIP_EASE = {"height", "foot_length"}


def chart_ease_cm(chart) -> float:
    if chart.measurement_type != "garment":
        return 0.0
    ease = float(chart.garment_ease_cm or 0)
    return ease if ease > 0 else 4.0


def body_from_worn_size(chart, size_label: str) -> dict[str, float] | None:
    """Turn a size that already fits into estimated body centimetres.

    Garment charts store the finished piece. Subtract that brand's ease so the
    number can be matched against another brand's body or garment chart.
    """
    row = next((item for item in chart.rows.all() if item.size_label == size_label), None)
    if row is None:
        return None
    ease = chart_ease_cm(chart)
    measurements: dict[str, float] = {}
    for measurement in row.measurements.all():
        value = (float(measurement.min_value) + float(measurement.max_value)) / 2
        if chart.measurement_type == "garment" and measurement.measure_key not in BODY_SKIP_EASE:
            value = max(0.0, value - ease)
        measurements[measurement.measure_key] = value
    return measurements
