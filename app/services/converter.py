def convert_shoe_size(base_mm: float) -> dict[str, str]:
    """Approximate cross-region shoe conversion."""
    cm = base_mm / 10
    if cm <= 0:
        return {}

    def half_size(value: float) -> str:
        rounded = round(value * 2) / 2
        return str(int(rounded)) if rounded.is_integer() else str(rounded)

    us_men = (cm / 2.54 * 3) - 22
    us_women = us_men + 1.5
    uk_men = us_men - 1
    eu = round(cm * 1.5 + 2, 0)
    jp = round(cm * 10, 0)
    return {
        "US Men": half_size(us_men),
        "US Women": half_size(us_women),
        "UK": half_size(uk_men),
        "EU": str(int(eu)),
        "JP/CM": f"{jp / 10:.1f}",
        "Mondopoint": f"{int(jp)} mm",
    }
