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
# Short labels that sit inside other words ("shipping", "robust"). Longer ones
# stay loose, because OCR often doubles a letter, as in "Cchest".
_MAX_PIXELS = 25_000_000
_OCR_TIMEOUT_SECONDS = 20
_WHOLE_WORD_LABELS = {"hip", "hips", "bust"}
_RANGES = {
    "chest": (40, 200),
    "waist": (40, 200),
    "hip": (40, 200),
    "height": (50, 250),
    "foot_length": (10, 40),
}
_NUMBER = r"(\d{1,3}(?:[.,]\d)?)"
_UNIT_WORDS = r"cm|mm|inches|inch|in(?![a-z])|นิ้ว|มม\.?"
_UNIT = r"(\s*(?:" + _UNIT_WORDS + r"""|["″”“]|''))?"""
# A unit written between the label and the number, as in "Chest (in) 36".
_HEADER_UNIT = re.compile(r"(?<![a-z])(cm|mm|inches|inch|in)(?![a-z])|นิ้ว|มม", re.IGNORECASE)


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
            word = re.escape(label)
            if label in _WHOLE_WORD_LABELS:
                word = rf"(?<![a-z]){word}(?![a-z])"
            pattern = re.compile(
                word + r"([^\d\n]{0,16})" + _NUMBER + _UNIT + r"(?:\s*[-–—~]\s*" + _NUMBER + _UNIT + r")?",
                flags,
            )
            for match in pattern.finditer(text):
                gap, number, unit, range_end = match.group(1, 2, 3, 4)
                if range_end:
                    ambiguous.add(key)
                    continue
                header = _HEADER_UNIT.search(gap)
                centimetres = _to_cm(number, unit or (header.group(0) if header else ""))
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
        # A small file can declare a huge picture; check before decoding it.
        if image.width * image.height > _MAX_PIXELS:
            raise ValueError("Could not read image")
        image.load()
    except (UnidentifiedImageError, Image.DecompressionBombError, OSError) as exc:
        raise ValueError("Could not read image") from exc
    if image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    try:
        languages = set(pytesseract.get_languages(config=""))
        lang = "eng+tha" if {"eng", "tha"} <= languages else "eng"
        return pytesseract.image_to_string(image, lang=lang, timeout=_OCR_TIMEOUT_SECONDS)
    except pytesseract.TesseractNotFoundError as exc:
        raise OcrUnavailable("Measurement reader is not installed") from exc
    except RuntimeError as exc:  # timeout, or Tesseract failed on this image
        raise ValueError("Could not read image") from exc


def _to_cm(raw: str, unit: str) -> float | None:
    try:
        value = float(raw.replace(",", "."))
    except ValueError:
        return None
    unit = unit.strip().lower().rstrip(".")
    if unit in {"in", "inch", "inches", "นิ้ว", '"', "″", "”", "“", "''"}:
        value *= 2.54
    elif unit in {"mm", "มม"}:
        value /= 10
    return round(value, 1)
