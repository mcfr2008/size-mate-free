BODY_SKIP_EASE = {"height", "foot_length"}
CLOTHING_EASE_KEYS = {"chest", "waist", "hip"}


def garment_ease_for_body_estimate(chart) -> float | None:
    """Ease the source stated, used only to turn a garment chart into body cm.

    Body charts and garment charts that store foot length need no ease and
    return 0. A garment chart with chest, waist, or hip and no stated ease
    returns None: the caller must not invent one.
    """
    if chart.measurement_type != "garment":
        return 0.0
    keys = {
        measurement.measure_key
        for row in chart.rows.all()
        for measurement in row.measurements.all()
    }
    if not keys & CLOTHING_EASE_KEYS:
        return 0.0
    ease = float(chart.garment_ease_cm or 0)
    if ease <= 0:
        return None
    return ease


def body_from_worn_size(chart, size_label: str) -> dict[str, float] | None:
    """Turn a size that already fits into estimated body centimetres.

    Garment charts store the finished piece. Subtract that brand's stated ease
    so the number can be matched against another brand. Returns None when the
    size is missing, or when a clothing garment chart does not state ease.
    """
    row = next((item for item in chart.rows.all() if item.size_label == size_label), None)
    if row is None:
        return None
    ease = garment_ease_for_body_estimate(chart)
    if ease is None:
        return None
    measurements: dict[str, float] = {}
    for measurement in row.measurements.all():
        value = (float(measurement.min_value) + float(measurement.max_value)) / 2
        if chart.measurement_type == "garment" and measurement.measure_key not in BODY_SKIP_EASE:
            value = max(0.0, value - ease)
        measurements[measurement.measure_key] = value
    return measurements


def published_sizes(chart, size_label: str | None = None) -> list[dict]:
    """Centimetre ranges copied from the chart, with no ease added or removed."""
    sizes = []
    for row in chart.rows.all():
        if size_label is not None and row.size_label != size_label:
            continue
        measures = {
            measurement.measure_key: {
                "min": round(float(measurement.min_value), 1),
                "max": round(float(measurement.max_value), 1),
            }
            for measurement in row.measurements.all()
        }
        sizes.append({"size": row.size_label, "measures": measures})
    return sizes


def _published_ranges(chart, size_label: str) -> dict[str, dict[str, float]] | None:
    row = next((item for item in chart.rows.all() if item.size_label == size_label), None)
    if row is None:
        return None
    return {
        measurement.measure_key: {
            "min": round(float(measurement.min_value), 1),
            "max": round(float(measurement.max_value), 1),
        }
        for measurement in row.measurements.all()
    }


def size_comparison(worn_chart, worn_label: str, target_chart, suggested_label: str, keys) -> list[dict]:
    """Published centimetre ranges for the size that fits and the size to buy."""
    worn = _published_ranges(worn_chart, worn_label)
    suggested = _published_ranges(target_chart, suggested_label)
    if not worn or not suggested:
        return []
    return [
        {"key": key, "worn": worn[key], "suggested": suggested[key]}
        for key in keys
        if key in worn and key in suggested
    ]
