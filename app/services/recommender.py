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
    ease_shift = 0.0
    if measurement_type == "garment" and measurement_input == "body":
        ease_shift = garment_ease_cm

    for row in chart_rows:
        total = 0.0
        weight_sum = 0.0
        for key, weight in weights.items():
            if key not in user or key not in row["measures"]:
                continue
            shift = FIT_SHIFT_CM[fit] if key not in ("height", "foot_length") else 0.0
            if measurement_type == "garment" and key not in ("height", "foot_length"):
                shift += ease_shift
            value = user[key] + shift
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
