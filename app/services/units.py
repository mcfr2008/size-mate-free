def to_cm(value: float, unit: str) -> float:
    if unit == "inch":
        return value * 2.54
    if unit == "mm":
        return value / 10
    return value
