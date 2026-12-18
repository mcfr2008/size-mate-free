from dataclasses import dataclass


@dataclass
class Range:
    min: float
    max: float


CATEGORY_WEIGHTS = {
    "tops": {"chest": 0.6, "waist": 0.2, "height": 0.2},
    "pants": {"waist": 0.5, "hip": 0.4, "height": 0.1},
    "dress": {"chest": 0.4, "waist": 0.3, "hip": 0.3},
    "shoes": {"foot_length": 1.0},
}

FIT_SHIFT_CM = {"slim": -2.0, "regular": 0.0, "loose": 3.0}


def dimension_score(value: float, r: Range, tolerance: float = 4.0) -> float:
    if r.min <= value <= r.max:
        return 1.0
    distance = r.min - value if value < r.min else value - r.max
    return max(0.0, 1 - distance / tolerance)


def _applied_shift(key: str, fit: str, measurement_type: str, measurement_input: str, garment_ease_cm: float) -> tuple[float, float]:
    """Ease the source stated, and the fit preference, added before a comparison.

    Height and foot length are never shifted. Ease is added only when a body
    measurement is compared with a garment chart.
    """
    if key in ("height", "foot_length"):
        return 0.0, 0.0
    ease = garment_ease_cm if measurement_type == "garment" and measurement_input == "body" else 0.0
    return ease, FIT_SHIFT_CM[fit]


def recommend_size(
    user: dict,
    chart_rows: list[dict],
    category: str,
    fit: str = "regular",
    measurement_type: str = "body",
    measurement_input: str = "body",
    garment_ease_cm: float = 0.0,
) -> list[dict]:
    weights = CATEGORY_WEIGHTS[category]
    results = []

    for row in chart_rows:
        total = 0.0
        weight_sum = 0.0
        for key, weight in weights.items():
            if key not in user or key not in row["measures"]:
                continue
            ease, preference = _applied_shift(key, fit, measurement_type, measurement_input, garment_ease_cm)
            value = user[key] + ease + preference
            total += dimension_score(value, row["measures"][key]) * weight
            weight_sum += weight

        if weight_sum > 0:
            results.append(
                {
                    "size": row["size_label"],
                    "confidence": round(total / weight_sum * 100, 1),
                    "coverage": round(weight_sum, 2),
                }
            )

    return sorted(results, key=lambda item: (item["confidence"], item["coverage"]), reverse=True)


def _cm(value: float) -> float:
    return round(value, 1)


def printed_edges(
    user: dict,
    chart_rows: list[dict],
    size_label: str,
    category: str,
    fit: str = "regular",
    measurement_type: str = "body",
    measurement_input: str = "body",
    garment_ease_cm: float = 0.0,
) -> list[dict]:
    """How far each entered number sits from the printed edges of one size.

    The compared number is the one the recommender uses: the entered centimetres,
    plus stated ease when a body measurement is read against a garment chart,
    plus the fit preference. Nothing else is added.
    """
    row = next((item for item in chart_rows if item["size_label"] == size_label), None)
    if row is None:
        return []
    edges = []
    for key in CATEGORY_WEIGHTS[category]:
        if key not in user or key not in row["measures"]:
            continue
        span = row["measures"][key]
        ease, preference = _applied_shift(key, fit, measurement_type, measurement_input, garment_ease_cm)
        value = user[key] + ease + preference
        low = float(span.min)
        high = float(span.max)
        edge = {
            "key": key,
            "ease_cm": _cm(ease),
            "fit_shift_cm": _cm(preference),
        }
        if value < low:
            edge["position"] = "below"
            edge["cm"] = _cm(low - value)
        elif value > high:
            edge["position"] = "above"
            edge["cm"] = _cm(value - high)
        elif low == high:
            edge["position"] = "exact"
        elif value == low:
            edge["position"] = "on_low"
        elif value == high:
            edge["position"] = "on_high"
        else:
            edge["position"] = "inside"
            edge["from_low_cm"] = _cm(value - low)
            edge["from_high_cm"] = _cm(high - value)
        edges.append(edge)
    return edges
