"""Read printed measurement numbers from a photo. Nothing is stored."""

import re
from io import BytesIO

_LABELS = (
    ("foot_length", ("foot length", "footlength", "insole", "ความยาวเท้า")),
    ("chest", ("chest", "bust", "รอบอก")),
    ("waist", ("waist", "รอบเอว")),
    ("hip", ("hip", "hips", "รอบสะโพก")),
    ("height", ("height", "ส่วนสูง")),
)
_RANGES = {
    "chest": (40, 200),
    "waist": (40, 200),
    "hip": (40, 200),
    "height": (50, 250),
    "foot_length": (10, 40),
}
_NUMBER = r"(\d{1,3}(?:[.,]\d)?)"
_UNIT = r"(\s*(?:cm|mm|in|inch|inches|นิ้ว|มม\.?))?"


class OcrUnavailable(RuntimeError):
    """The machine has no program that can read text in an image."""


def parse_measurements(text: str) -> dict:
    """Pull a single labelled centimetre value per measurement.

    A range, or two different numbers for the same label, is ambiguous and is
    left out. The caller must not invent a value to replace it.
    """
    found: dict[str, list[float]] = {key: [] for key, _ in _LABELS}
    ambiguous: set[str] = set()
    for key, labels in _LABELS:
        for label in labels:
            flags = re.IGNORECASE if label.isascii() else 0
            pattern = re.compile(
                re.escape(label) + r"[^\d\n]{0,16}" + _NUMBER + r"(?:\s*[-–—~]\s*" + _NUMBER + r")?" + _UNIT,
                flags,
            )
            for match in pattern.finditer(text):
                if match.group(2):
                    ambiguous.add(key)
                    continue
                centimetres = _to_cm(match.group(1), match.group(3) or "")
                low, high = _RANGES[key]
                if centimetres is None or not low <= centimetres <= high:
                    continue
                found[key].append(centimetres)
    measurements = {}
    for key, values in found.items():
        unique = set(values)
        if len(unique) > 1:
            ambiguous.add(key)
        elif len(unique) == 1 and key not in ambiguous:
            measurements[key] = unique.pop()
    return {"measurements_cm": measurements, "ambiguous": sorted(ambiguous)}


def read_image_text(content: bytes) -> str:
    """OCR an image held in memory. The bytes are not written anywhere."""
    try:
        import pytesseract
        from PIL import Image, UnidentifiedImageError
    except ImportError as exc:
        raise OcrUnavailable("Measurement reader is not installed") from exc
    try:
        image = Image.open(BytesIO(content))
        image.load()
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("Could not read image") from exc
    if image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    try:
        languages = set(pytesseract.get_languages(config=""))
        lang = "eng+tha" if {"eng", "tha"} <= languages else "eng"
        return pytesseract.image_to_string(image, lang=lang)
    except pytesseract.TesseractNotFoundError as exc:
        raise OcrUnavailable("Measurement reader is not installed") from exc


def _to_cm(raw: str, unit: str) -> float | None:
    try:
        value = float(raw.replace(",", "."))
    except ValueError:
        return None
    unit = unit.strip().lower().rstrip(".")
    if unit in {"in", "inch", "inches", "นิ้ว"}:
        value *= 2.54
    elif unit in {"mm", "มม"}:
        value /= 10
    return round(value, 1)
