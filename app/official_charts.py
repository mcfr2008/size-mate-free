"""Official body and foot charts with stated units and source URLs.

Only measurements copied from an official chart are included. Sample ranges
and tables that do not state a unit stay out of this list.
"""

from dataclasses import dataclass

from app.shoe_sources import GAP_JP, GU_HIGH_TOP, GU_OXFORD, MUJI_US
from app.thai_sources import NANYANG_KHYA, WARRIX_CHEER


@dataclass(frozen=True)
class OfficialChart:
    brand: str
    category: str
    gender: str
    region: str
    source_url: str
    rows: tuple[tuple[str, tuple[tuple[str, float, float], ...]], ...]
    measurement_type: str = "body"
    garment_ease_cm: float = 0.0


def _label(value: float) -> str:
    return str(int(value)) if float(value).is_integer() else str(value)


def _flat_cm(value: float) -> tuple[float, float]:
    return (value, value)


def _zara_flat_row(
    label: str,
    *,
    chest: float | None = None,
    waist: float | None = None,
    hip: float | None = None,
) -> tuple[str, tuple[tuple[str, float, float], ...]]:
    measures: list[tuple[str, float, float]] = []
    if chest is not None:
        measures.append(("chest", *_flat_cm(chest)))
    if waist is not None:
        measures.append(("waist", *_flat_cm(waist)))
    if hip is not None:
        measures.append(("hip", *_flat_cm(hip)))
    return (label, tuple(measures))


def _inches(low: float, high: float) -> tuple[float, float]:
    return (round(low * 2.54, 2), round(high * 2.54, 2))


def _inches_point(value: float) -> tuple[float, float]:
    converted = round(value * 2.54, 2)
    return (converted, converted)


def _body(label: str, chest: tuple[float, float] | None, waist: tuple[float, float], hip: tuple[float, float]) -> tuple:
    measures = []
    if chest is not None:
        measures.append(("chest", chest[0], chest[1]))
    measures.append(("waist", waist[0], waist[1]))
    measures.append(("hip", hip[0], hip[1]))
    return (label, tuple(measures))


def _point(label: str, centimeters: float) -> tuple:
    return (label, (("foot_length", centimeters, centimeters),))


def _adidas_shoes() -> list[OfficialChart]:
    heel = (
        22.1, 22.5, 22.9, 23.3, 23.8, 24.2, 24.6, 25.0, 25.5, 25.9,
        26.3, 26.7, 27.1, 27.6, 28.0, 28.4, 28.8, 29.3, 29.7, 30.1,
        30.5, 31.0, 31.4, 31.8, 32.6, 33.5, 34.3, 35.2,
    )
    men = (
        4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5,
        11, 11.5, 12, 12.5, 13, 13.5, 14, 14.5, 15, 16, 17, 18, 19, 20,
    )
    women = (
        5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5,
        11, 11.5, 12, 12.5, 13, 13.5, 14, 14.5, 15, 15.5,
    )
    url = "https://www.adidas.com/us/help/size_charts/men-shoes"
    return [
        OfficialChart(
            "Adidas", "shoes", "men", "US", url,
            tuple(_point(f"US {_label(size)}", cm) for size, cm in zip(men, heel)),
        ),
        OfficialChart(
            "Adidas", "shoes", "women", "US", url,
            tuple(_point(f"US {_label(size)}", cm) for size, cm in zip(women, heel)),
        ),
    ]


def _levis_charts() -> list[OfficialChart]:
    url = "https://www.levi.com/US/en_US/info/sizeguide"
    men_tops = (
        _body("XS", _inches(32, 34), _inches(26, 28), _inches(32, 34)),
        _body("S", _inches(35, 37), _inches(29, 31), _inches(35, 37)),
        _body("M", _inches(38, 40), _inches(32, 34), _inches(38, 40)),
        _body("L", _inches(41, 43), _inches(35, 37), _inches(41, 43)),
        _body("XL", _inches(44, 46), _inches(38, 40), _inches(44, 46)),
    )
    men_pants = tuple(
        (str(size), (("waist", *_inches(waist_lo, waist_hi)), ("hip", *_inches(seat_lo, seat_hi))))
        for size, waist_lo, waist_hi, seat_lo, seat_hi in (
            (28, 28.5, 29, 34.5, 35),
            (29, 29.5, 30, 35.5, 36),
            (30, 30.5, 31, 36.5, 37),
            (31, 31.5, 32, 37.5, 38),
            (32, 32.5, 33, 38.5, 39),
            (33, 33.5, 34, 39.5, 40),
            (34, 34.5, 35, 40.5, 41),
            (36, 36.5, 37.5, 42.5, 43.5),
            (38, 38.5, 39.5, 44.5, 45.5),
        )
    )
    women_tops = (
        _body("XS", _inches(31, 32), _inches(24.5, 25.5), _inches(33, 34)),
        _body("S", _inches(33, 34), _inches(26.5, 27.5), _inches(35, 36)),
        _body("M", _inches(35, 36), _inches(28.75, 29.75), _inches(37, 38)),
        _body("L", _inches(37.5, 38.5), _inches(31.25, 32.25), _inches(39.5, 40.5)),
        _body("XL", _inches(40, 41), _inches(34.25, 35.25), _inches(42, 43)),
    )
    women_pants = tuple(
        (jean, (("waist", *_inches_point(waist)), ("hip", *_inches_point(hip))))
        for jean, waist, hip in (
            ("24", 25.25, 34),
            ("25", 26.25, 35),
            ("26", 27.25, 36),
            ("27", 28.25, 37),
            ("28", 29.25, 38),
            ("29", 30.25, 39),
            ("30", 31.25, 40),
            ("31", 32.25, 41),
            ("32", 33.25, 42),
            ("33", 34.25, 43),
            ("34", 35.25, 44),
        )
    )
    women_dress = (
        _body("XXS", _inches_point(31), _inches_point(24.25), _inches_point(34)),
        _body("XS", _inches_point(33), _inches_point(26.25), _inches_point(36)),
        _body("S", _inches_point(35), _inches_point(28.25), _inches_point(38)),
        _body("M", _inches_point(37), _inches_point(30.25), _inches_point(40)),
        _body("L", _inches_point(39.5), _inches_point(32.75), _inches_point(42.5)),
        _body("XL", _inches_point(42.5), _inches_point(35.75), _inches_point(45.5)),
        _body("XXL", _inches_point(45.5), _inches_point(38.75), _inches_point(48.5)),
    )
    men_shoe_pairs = (
        (5, 23),
        (5.5, 23.5),
        (6, 24),
        (6.5, 24.5),
        (7, 25),
        (7.5, 25.5),
        (8, 26),
        (8.5, 26.5),
        (9, 27),
        (9.5, 27.5),
        (10, 28),
        (10.5, 28.5),
        (11, 29),
        (11.5, 29.5),
        (12, 30),
        (12.5, 30.5),
        (13, 31),
        (13.5, 31.5),
        (14, 32),
        (15, 32.5),
        (16, 33),
    )
    women_shoe_pairs = (
        (5, 22),
        (5.5, 22.5),
        (6, 23),
        (6.5, 23.5),
        (7, 24),
        (7.5, 24.5),
        (8, 25),
        (8.5, 25.5),
        (9, 26),
        (9.5, 26.5),
        (10, 27),
        (10.5, 27.5),
        (11, 28),
        (11.5, 28.5),
        (12, 29),
        (13, 29.5),
    )
    return [
        OfficialChart("Levi's", "tops", "men", "US", url, men_tops),
        OfficialChart("Levi's", "pants", "men", "US", url, men_pants),
        OfficialChart("Levi's", "tops", "women", "US", url, women_tops),
        OfficialChart("Levi's", "pants", "women", "US", url, women_pants),
        OfficialChart("Levi's", "dress", "women", "US", url, women_dress),
        OfficialChart(
            "Levi's",
            "shoes",
            "men",
            "US",
            url,
            tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in men_shoe_pairs),
        ),
        OfficialChart(
            "Levi's",
            "shoes",
            "women",
            "US",
            url,
            tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in women_shoe_pairs),
        ),
    ]


def _nike_inch_body(
    spec: tuple[tuple[str, float, float, float, float, float, float], ...],
    *,
    include_chest: bool,
) -> tuple[tuple, ...]:
    rows = []
    for label, chest_lo, chest_hi, waist_lo, waist_hi, hip_lo, hip_hi in spec:
        chest = _inches(chest_lo, chest_hi) if include_chest else None
        rows.append(_body(label, chest, _inches(waist_lo, waist_hi), _inches(hip_lo, hip_hi)))
    return tuple(rows)


def _nike_shoe_chart(gender: str, region: str, url: str, pairs: tuple[tuple[float, float], ...]) -> OfficialChart:
    rows = tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in pairs)
    return OfficialChart("Nike", "shoes", gender, region, url, rows)


def _nike_extra_charts() -> list[OfficialChart]:
  men_tops_url = "https://www.nike.com/size-fit/mens-tops-alpha"
  men_pants_url = "https://www.nike.com/size-fit/mens-bottoms-alpha"
  women_pants_url = "https://www.nike.com/size-fit/womens-bottoms-alpha"
  men_shoes_url = "https://www.nike.com/size-fit/mens-footwear"
  women_shoes_url = "https://www.nike.com/size-fit/womens-footwear"

  men_tops = _nike_inch_body(
    (
      ("XXS", 28.1, 31.5, 22.5, 25.5, 28.5, 31.5),
      ("XS", 31.5, 35, 25.5, 29, 31.5, 35),
      ("S", 35, 37.5, 29, 32, 35, 37.5),
      ("M", 37.5, 41, 32, 35, 37.5, 41),
      ("L", 41, 44, 35, 38, 41, 44),
      ("XL", 44, 48.5, 38, 43, 44, 47),
      ("XXL", 48.5, 53.5, 43, 47.5, 47, 50.5),
      ("3XL", 53.5, 58, 47.5, 52.5, 50.5, 53.5),
      ("4XL", 58, 63, 52.5, 57, 53.5, 58.5),
    ),
    include_chest=True,
  )
  men_pants = _nike_inch_body(
    (
      ("XXS", 0, 0, 22.5, 25.5, 28.5, 31.5),
      ("XS", 0, 0, 25.5, 29, 31.5, 35),
      ("S", 0, 0, 29, 32, 35, 37.5),
      ("M", 0, 0, 32, 35, 37.5, 41),
      ("L", 0, 0, 35, 38, 41, 44),
      ("XL", 0, 0, 38, 43, 44, 47),
      ("XXL", 0, 0, 43, 47.5, 47, 50.5),
      ("3XL", 0, 0, 47.5, 52.5, 50.5, 53.5),
      ("4XL", 0, 0, 52.5, 57, 53.5, 58.5),
    ),
    include_chest=False,
  )
  women_pants = _nike_inch_body(
    (
      ("XXS", 0, 0, 21.25, 23.5, 30.5, 33),
      ("XS", 0, 0, 23.5, 26, 33, 35.5),
      ("S", 0, 0, 26, 29, 35.5, 38.5),
      ("M", 0, 0, 29, 31.5, 38.5, 41),
      ("L", 0, 0, 31.5, 34.5, 41, 44),
      ("XL", 0, 0, 34.5, 38.5, 44, 47),
      ("XXL", 0, 0, 38.5, 42.5, 47, 50),
      ("0X", 0, 0, 40, 43, 48, 51),
      ("1X", 0, 0, 43, 45.5, 51, 54),
      ("2X", 0, 0, 45.5, 49, 54, 57),
      ("3X", 0, 0, 49, 53, 57, 61),
      ("4X", 0, 0, 53, 57, 61, 65),
    ),
    include_chest=False,
  )
  men_shoe_pairs = (
    (3.5, 22.5),
    (4, 23),
    (4.5, 23.5),
    (5, 23.5),
    (5.5, 24),
    (6, 24),
    (6.5, 24.5),
    (7, 25),
    (7.5, 25.5),
    (8, 26),
    (8.5, 26.5),
    (9, 27),
    (9.5, 27.5),
    (10, 28),
    (10.5, 28.5),
    (11, 29),
    (11.5, 29.5),
    (12, 30),
    (12.5, 30.5),
    (13, 31),
    (13.5, 31.5),
    (14, 32),
    (14.5, 32.5),
    (15, 33),
    (15.5, 33.5),
    (16, 34),
    (16.5, 34.5),
    (17, 35),
    (17.5, 35.5),
    (18, 36),
    (18.5, 36.5),
    (19, 37),
    (19.5, 37.5),
    (20, 38),
    (20.5, 38.5),
    (21, 39),
    (21.5, 39.5),
    (22, 40),
  )
  women_shoe_pairs = (
    (3.5, 21),
    (4, 21),
    (4.5, 21.5),
    (5, 22),
    (5.5, 22.5),
    (6, 23),
    (6.5, 23.5),
    (7, 24),
    (7.5, 24.5),
    (8, 25),
    (8.5, 25.5),
    (9, 26),
    (9.5, 26.5),
    (10, 27),
    (10.5, 27.5),
    (11, 28),
    (11.5, 28.5),
    (12, 29),
    (12.5, 29.5),
    (13, 30),
    (13.5, 30.5),
    (14, 31),
    (14.5, 31.5),
    (15, 32),
    (15.5, 32.5),
    (16, 33),
    (16.5, 33.5),
    (17, 34),
    (17.5, 34.5),
    (18, 35),
    (18.5, 35.5),
    (19, 36),
    (19.5, 36.5),
    (20, 37),
    (20.5, 37.5),
    (21, 38),
    (21.5, 38.5),
    (22, 39),
    (22.5, 39.5),
  )
  women_dress_url = "https://www.nike.com/size-fit/womens-skirt-dress"
  women_dress = _nike_inch_body(
    (
      ("XXS", 27.5, 29.5, 21.25, 23.5, 30.5, 33),
      ("XS", 29.5, 32.5, 23.5, 26, 33, 35.5),
      ("S", 32.5, 35.5, 26, 29, 35.5, 38.5),
      ("M", 35.5, 38, 29, 31.5, 38.5, 41),
      ("L", 38, 41, 31.5, 34.5, 41, 44),
      ("XL", 41, 44.5, 34.5, 38.5, 44, 47),
      ("XXL", 44.5, 48.5, 38.5, 42.5, 47, 50),
      ("0X", 44, 47, 40, 43, 48, 51),
      ("1X", 47, 49.5, 43, 45.5, 51, 54),
      ("2X", 49.5, 52, 45.5, 49, 54, 57),
      ("3X", 52, 55, 49, 53, 57, 61),
      ("4X", 55, 58, 53, 57, 61, 65),
    ),
    include_chest=True,
  )
  return [
    OfficialChart("Nike", "tops", "men", "US", men_tops_url, men_tops),
    OfficialChart("Nike", "pants", "men", "US", men_pants_url, men_pants),
    OfficialChart("Nike", "pants", "women", "US", women_pants_url, women_pants),
    OfficialChart("Nike", "dress", "women", "US", women_dress_url, women_dress),
    _nike_shoe_chart("men", "US", men_shoes_url, men_shoe_pairs),
    _nike_shoe_chart("women", "US", women_shoes_url, women_shoe_pairs),
  ]


def _puma_shoes() -> list[OfficialChart]:
    url = "https://au.puma.com/au/en/help/size-guide"
    men_pairs = (
        (4, 22),
        (4.5, 22.5),
        (5, 23),
        (5.5, 23.5),
        (6, 24),
        (6.5, 24.5),
        (7, 25),
        (7.5, 25.5),
        (8, 26),
        (8.5, 26.5),
        (9, 27),
        (9.5, 27.5),
        (10, 28),
        (10.5, 28.5),
        (11, 29),
        (11.5, 29.5),
        (12, 30),
        (12.5, 30.5),
        (13, 31),
        (14, 31.5),
        (15, 32),
        (16, 32.5),
        (17, 33),
        (18, 33.5),
    )
    women_pairs = (
        (4, 20.5),
        (4.5, 21),
        (5, 21.5),
        (5.5, 22),
        (6, 22.5),
        (6.5, 23),
        (7, 23.5),
        (7.5, 24),
        (8, 24.5),
        (8.5, 25),
        (9, 25.5),
        (9.5, 26),
        (10, 26.5),
        (10.5, 27),
        (11, 27.5),
    )
    return [
        OfficialChart(
            "Puma",
            "shoes",
            "men",
            "AU",
            url,
            tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in men_pairs),
        ),
        OfficialChart(
            "Puma",
            "shoes",
            "women",
            "AU",
            url,
            tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in women_pairs),
        ),
    ]


def _hm_women_shoes() -> OfficialChart:
    url = "https://id.hm.com/en/pages/size-guide-women"
    pairs = (
        (34, 21.6),
        (35, 22.3),
        (36, 23.0),
        (37, 23.6),
        (38, 24.3),
        (39, 25.0),
        (40, 25.6),
        (41, 26.3),
        (42, 26.9),
    )
    return OfficialChart(
        "H&M",
        "shoes",
        "women",
        "ID",
        url,
        tuple(_point(f"EU {size}", cm) for size, cm in pairs),
    )


def _asics_nz_charts() -> list[OfficialChart]:
    url = "https://www.asics.com/nz/en-nz/size-guide"
    men_shoe_pairs = (
        (4, 22.5),
        (5, 23.5),
        (5.5, 24.0),
        (6, 24.5),
        (6.5, 25.0),
        (7, 25.5),
        (7.5, 25.75),
        (8, 26.0),
        (8.5, 26.5),
        (9, 27.0),
        (9.5, 27.5),
        (10, 28.0),
        (10.5, 28.25),
        (11, 28.5),
        (11.5, 29.0),
        (12, 29.5),
        (12.5, 30.0),
        (13, 30.5),
        (13.5, 30.75),
        (14, 31.0),
        (15, 32.0),
        (16, 33.0),
    )
    women_shoe_pairs = (
        (5, 22.0),
        (5.5, 22.5),
        (6, 23.0),
        (6.5, 23.5),
        (7, 24.0),
        (7.5, 24.5),
        (8, 25.0),
        (8.5, 25.5),
        (9, 25.75),
        (9.5, 26.0),
        (10, 26.5),
        (10.5, 27.0),
        (11, 27.5),
        (11.5, 28.0),
        (12, 28.5),
        (12.5, 28.75),
        (13, 29.0),
    )
    men_tops = (
        _body("XS", (87, 93), (74, 80), (87, 92)),
        _body("S", (93, 99), (80, 86), (92, 98)),
        _body("M", (99, 105), (86, 92), (98, 104)),
        _body("L", (105, 111), (92, 99), (104, 110)),
        _body("XL", (111, 117), (99, 107), (110, 116)),
        _body("2XL", (117, 126), (107, 115), (116, 124)),
        _body("3XL", (126, 133), (115, 126), (124, 132)),
    )
    women_tops = (
        _body("XS", (78, 84), (63, 67), (86, 91)),
        _body("S", (84, 90), (67, 73), (91, 97)),
        _body("M", (90, 96), (73, 79), (97, 103)),
        _body("L", (96, 103), (79, 86), (103, 110)),
        _body("XL", (103, 111), (86, 95), (110, 117)),
        _body("2XL", (111, 119), (95, 104), (117, 125)),
    )
    return [
        OfficialChart(
            "ASICS",
            "shoes",
            "men",
            "US",
            url,
            tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in men_shoe_pairs),
        ),
        OfficialChart(
            "ASICS",
            "shoes",
            "women",
            "US",
            url,
            tuple(_point(f"US {_label(us_size)}", cm) for us_size, cm in women_shoe_pairs),
        ),
        OfficialChart("ASICS", "tops", "men", "NZ", url, men_tops),
        OfficialChart("ASICS", "tops", "women", "NZ", url, women_tops),
        OfficialChart("ASICS", "dress", "women", "NZ", url, women_tops),
    ]


def _measure_row(label: str, *measures: tuple[str, float, float]) -> tuple:
    return (label, measures)


def _waist_span(rows: tuple[tuple[int, float], ...]) -> tuple[tuple, ...]:
    """Turn official bottom waist point sizes into ranges between adjacent sizes."""
    spans: list[tuple] = []
    for index, (size_label, waist_cm) in enumerate(rows):
        if index == 0:
            low = waist_cm - (rows[index + 1][1] - waist_cm) / 2
        else:
            low = (rows[index - 1][1] + waist_cm) / 2
        if index == len(rows) - 1:
            high = waist_cm + (waist_cm - rows[index - 1][1]) / 2
        else:
            high = (waist_cm + rows[index + 1][1]) / 2
        spans.append(_measure_row(str(size_label), ("waist", round(low, 2), round(high, 2))))
    return tuple(spans)


def _cos_charts() -> list[OfficialChart]:
    apparel_url = "https://www.cos.com/ja-jp/customer-service/size-guide"
    men_tops = (
        _body("XS", (84, 84), (72, 72), (86, 86)),
        _body("S", (88, 92), (76, 80), (90, 94)),
        _body("M", (96, 100), (84, 88), (98, 102)),
        _body("L", (104, 108), (92, 96), (106, 110)),
        _body("XL", (112, 112), (100, 100), (114, 114)),
    )
    women_body = (
        _body("XS", (76, 80), (60, 64), (84, 88)),
        _body("S", (84, 88), (68, 72), (92, 96)),
        _body("M", (92, 96), (76, 80), (99, 102)),
        _body("L", (100, 100), (85, 85), (105, 105)),
    )
    men_pants = tuple(
        (label, tuple(measure for measure in measures if measure[0] != "chest"))
        for label, measures in men_tops
    )
    women_pants = tuple(
        (label, tuple(measure for measure in measures if measure[0] != "chest"))
        for label, measures in women_body
    )
    women_shoes_url = "https://th.cos.com/th_en/size-guide-see"
    women_shoe_pairs = (
        (3.5, 22.9),
        (4, 23.6),
        (5, 24.2),
        (6, 24.9),
        (6.5, 25.2),
        (7.5, 26.1),
    )
    men_shoes_url = "https://ae.cos.com/en/fragments/pdp/size-guide/size-guide-men"
    men_shoe_pairs = (
        (5, 24.3),
        (6, 25.0),
        (6.5, 25.6),
        (7.5, 26.3),
        (8, 26.9),
        (9, 27.6),
        (9.5, 28.3),
        (10.5, 29.0),
        (11, 29.5),
        (12, 30.0),
    )
    women_shoe_rows = tuple(
        _point(f"UK {_label(uk)}", cm) for uk, cm in women_shoe_pairs
    )
    men_shoe_rows = tuple(
        _point(f"UK {_label(uk)}", cm) for uk, cm in men_shoe_pairs
    )
    return [
        OfficialChart("COS", "tops", "men", "JP", apparel_url, men_tops),
        OfficialChart("COS", "pants", "men", "JP", apparel_url, men_pants),
        OfficialChart("COS", "tops", "women", "JP", apparel_url, women_body),
        OfficialChart("COS", "pants", "women", "JP", apparel_url, women_pants),
        OfficialChart("COS", "dress", "women", "JP", apparel_url, women_body),
        OfficialChart("COS", "shoes", "women", "TH", women_shoes_url, women_shoe_rows),
        OfficialChart("COS", "shoes", "men", "AE", men_shoes_url, men_shoe_rows),
    ]


def _uniqlo_jp_charts() -> list[OfficialChart]:
    men_url = "https://www.uniqlo.com/jp/ja/size/dimension_men.html"
    women_url = "https://www.uniqlo.com/jp/ja/size/dimension_women.html"
    men_tops = (
        _measure_row("XS", ("chest", 78, 84), ("waist", 66, 72)),
        _measure_row("S", ("chest", 80, 88), ("waist", 68, 76)),
        _measure_row("M", ("chest", 88, 96), ("waist", 76, 84)),
        _measure_row("L", ("chest", 96, 104), ("waist", 84, 92)),
        _measure_row("XL", ("chest", 104, 112), ("waist", 92, 100)),
        _measure_row("XXL", ("chest", 112, 120), ("waist", 100, 108)),
        _measure_row("3XL", ("chest", 120, 128), ("waist", 108, 116)),
    )
    women_body = (
        _body("XS", (73, 79), (57, 63), (80, 86)),
        _body("S", (77, 83), (61, 67), (84, 90)),
        _body("M", (81, 87), (65, 71), (88, 94)),
        _body("L", (85, 91), (69, 75), (92, 98)),
        _body("XL", (91, 97), (75, 81), (98, 104)),
        _body("XXL", (97, 103), (81, 87), (104, 110)),
        _body("3XL", (103, 109), (87, 93), (110, 116)),
    )
    women_pants = tuple(
        (label, tuple(measure for measure in measures if measure[0] != "chest"))
        for label, measures in women_body
    )
    men_waist_points = (
        (27, 68.5),
        (28, 71.0),
        (29, 73.5),
        (30, 76.0),
        (31, 78.5),
        (32, 81.5),
        (33, 84.0),
        (34, 86.5),
        (35, 89.0),
        (36, 91.5),
        (37, 94.0),
        (38, 96.5),
        (40, 101.5),
        (42, 106.5),
        (44, 112.0),
        (46, 117.0),
        (48, 122.0),
    )
    men_pants = _waist_span(men_waist_points)
    # JP product size page: 対応サイズ is the body foot length (cm) to pick that label.
    shoes_url = "https://www.uniqlo.com/jp/ja/size/451108_size.html"
    shoe_labels = (
        22.5,
        23.0,
        23.5,
        24.0,
        24.5,
        25.0,
        25.5,
        26.0,
        26.5,
        27.0,
        27.5,
        28.0,
    )
    shoe_rows = tuple(_point(f"JP {_label(size)}", size) for size in shoe_labels)
    return [
        OfficialChart("Uniqlo", "tops", "men", "JP", men_url, men_tops),
        OfficialChart("Uniqlo", "pants", "men", "JP", men_url, men_pants),
        OfficialChart("Uniqlo", "tops", "women", "JP", women_url, women_body),
        OfficialChart("Uniqlo", "pants", "women", "JP", women_url, women_pants),
        OfficialChart("Uniqlo", "dress", "women", "JP", women_url, women_body),
        OfficialChart("Uniqlo", "shoes", "men", "JP", shoes_url, shoe_rows),
        OfficialChart("Uniqlo", "shoes", "women", "JP", shoes_url, shoe_rows),
    ]


def _new_balance_apparel() -> list[OfficialChart]:
    """Centimeter columns from New Balance Spain official apparel guide (inches table on same page)."""
    url = "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"
    men = (
        _body("XS", (84, 89), (69, 74), (81, 86)),
        _body("S", (89, 97), (74, 79), (86, 94)),
        _body("M", (97, 104), (79, 86), (94, 102)),
        _body("L", (104, 112), (86, 94), (102, 109)),
        _body("XL", (112, 122), (94, 104), (109, 117)),
        _body("2XL", (122, 135), (104, 117), (117, 127)),
        _body("3XL", (135, 145), (117, 127), (127, 137)),
    )
    women = (
        _body("XXS", (71, 76), (56, 61), (79, 84)),
        _body("XS", (76, 81), (61, 66), (84, 89)),
        _body("S", (81, 89), (66, 71), (89, 97)),
        _body("M", (89, 94), (71, 79), (97, 102)),
        _body("L", (94, 102), (79, 86), (102, 109)),
        _body("XL", (102, 112), (86, 97), (109, 119)),
        _body("2XL", (112, 119), (97, 107), (119, 127)),
    )
    men_pants = tuple(
        (label, tuple(measure for measure in measures if measure[0] != "chest"))
        for label, measures in men
    )
    women_pants = tuple(
        (label, tuple(measure for measure in measures if measure[0] != "chest"))
        for label, measures in women
    )
    return [
        OfficialChart("New Balance", "tops", "men", "ES", url, men),
        OfficialChart("New Balance", "pants", "men", "ES", url, men_pants),
        OfficialChart("New Balance", "tops", "women", "ES", url, women),
        OfficialChart("New Balance", "pants", "women", "ES", url, women_pants),
        OfficialChart("New Balance", "dress", "women", "ES", url, women),
    ]


def _new_balance_shoes() -> list[OfficialChart]:
    url = "https://www.newbalance.com/size-guide.html"
    men_rows = []
    women_rows = []
    size = 2.5
    while size <= 20:
        centimeters = round(size + 18, 1)
        men_rows.append(_point(f"US {_label(size)}", centimeters))
        women_rows.append(_point(f"US {_label(size + 1.5)}", centimeters))
        size = round(size + 0.5, 1)
    return [
        OfficialChart("New Balance", "shoes", "men", "US", url, tuple(men_rows)),
        OfficialChart("New Balance", "shoes", "women", "US", url, tuple(women_rows)),
    ]


def _hm_women() -> tuple[tuple, ...]:
    letters = (
        "XXS", "XS", "S", "S", "M", "M", "L", "L", "XL", "XL", "XXL", "XXL", "3XL", "3XL",
    )
    eur = (32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58)
    chest = (
        (74, 78), (78, 82), (82, 86), (86, 90), (90, 94), (94, 98), (98, 102),
        (102, 107), (107, 113), (113, 119), (119, 125), (125, 131), (131, 137), (137, 143),
    )
    waist = (
        (58, 62), (62, 66), (66, 70), (70, 74), (74, 78), (78, 82.5), (82.5, 87.5),
        (87.5, 93), (93, 99), (99, 105), (105, 111), (111, 117.5), (117.5, 124.5), (124.5, 131.5),
    )
    hip = (
        (79, 83), (83, 87), (87, 91), (91, 94.5), (94.5, 97.5), (97.5, 100.5), (100.5, 103.5),
        (103.5, 107.5), (107.5, 112.5), (112.5, 117.5), (117.5, 122.5), (122.5, 128), (128, 134), (134, 140),
    )
    return tuple(
        _body(f"EUR {size} ({letter})", chest_range, waist_range, hip_range)
        for size, letter, chest_range, waist_range, hip_range in zip(eur, letters, chest, waist, hip)
    )


def _zara_garment_charts() -> list[OfficialChart]:
    """Flat garment cm from Zara TH product Product Measurements dialogs."""
    dress_url = "https://www.zara.com/th/en/long-satin-dress-p07871061.html"
    dress_rows = (
        _zara_flat_row("XS", chest=34.0, waist=33.0, hip=46.0),
        _zara_flat_row("S", chest=36.0, waist=35.0, hip=48.0),
        _zara_flat_row("M", chest=38.0, waist=37.0, hip=50.0),
        _zara_flat_row("L", chest=40.0, waist=39.0, hip=52.0),
        _zara_flat_row("XL", chest=42.0, waist=41.0, hip=54.0),
        _zara_flat_row("XXL", chest=44.0, waist=43.0, hip=56.0),
    )
    tops_url = "https://www.zara.com/th/en/fitted-cotton-t-shirt-p06145101.html"
    tops_rows = (
        _zara_flat_row("S", chest=44.5),
        _zara_flat_row("M", chest=47.5),
        _zara_flat_row("L", chest=50.5),
    )
    pants_url = "https://www.zara.com/th/en/cotton-pleated-trousers-p06145100.html"
    pants_rows = (
        _zara_flat_row("S", waist=29.5, hip=42.5),
        _zara_flat_row("M", waist=31.0, hip=44.5),
        _zara_flat_row("L", waist=32.5, hip=46.5),
    )
    men_tops_url = "https://www.zara.com/th/en/basic-medium-weight-t-shirt--02-p01887411.html"
    men_tops_rows = (
        _zara_flat_row("S", chest=53.0),
        _zara_flat_row("M", chest=55.0),
        _zara_flat_row("L", chest=57.0),
        _zara_flat_row("XL", chest=59.0),
        _zara_flat_row("XXL", chest=61.0),
    )
    men_pants_url = "https://www.zara.com/th/en/relaxed-fit-pleated-trousers-p05070805.html"
    men_pants_rows = (
        _zara_flat_row("EU 36 (US 29)", waist=40.5, hip=54.5),
        _zara_flat_row("EU 38 (US 30)", waist=41.5, hip=56.5),
        _zara_flat_row("EU 40 (US 31)", waist=42.5, hip=58.5),
        _zara_flat_row("EU 42 (US 32)", waist=43.5, hip=60.5),
        _zara_flat_row("EU 44 (US 34)", waist=44.5, hip=62.5),
    )
    women_shoes_url = "https://www.zara.com/th/en/bow-heeled-shoes-p13237810.html"
    women_shoes_rows = (
        _point("EU 35", 23.0),
        _point("EU 36", 23.5),
        _point("EU 37", 24.0),
        _point("EU 38", 24.5),
        _point("EU 39", 25.5),
        _point("EU 40", 26.0),
        _point("EU 41", 26.5),
        _point("EU 42", 27.5),
    )
    men_shoes_url = "https://www.zara.com/th/en/leather-shoes-p12481820.html"
    men_shoes_rows = (
        _point("EU 39", 25.5),
        _point("EU 40", 26.0),
        _point("EU 41", 26.5),
        _point("EU 42", 27.0),
        _point("EU 43", 27.5),
        _point("EU 44", 28.5),
        _point("EU 45", 29.0),
    )
    garment = "garment"
    zara_ease_cm = {"dress": 4.0, "tops": 4.0, "pants": 3.0, "shoes": 0.0}

    def zara_chart(category: str, gender: str, url: str, rows: tuple) -> OfficialChart:
        return OfficialChart(
            "Zara",
            category,
            gender,
            "TH",
            url,
            rows,
            measurement_type=garment,
            garment_ease_cm=zara_ease_cm[category],
        )

    return [
        zara_chart("dress", "women", dress_url, dress_rows),
        zara_chart("tops", "women", tops_url, tops_rows),
        zara_chart("pants", "women", pants_url, pants_rows),
        zara_chart("tops", "men", men_tops_url, men_tops_rows),
        zara_chart("pants", "men", men_pants_url, men_pants_rows),
        zara_chart("shoes", "women", women_shoes_url, women_shoes_rows),
        zara_chart("shoes", "men", men_shoes_url, men_shoes_rows),
    ]


def official_charts() -> tuple[OfficialChart, ...]:
    nike_women_tops = (
        _body("XXS", (70, 76), (54, 60), (78, 84)),
        _body("XS", (76, 83), (60, 67), (84, 91)),
        _body("S", (83, 90), (67, 74), (91, 98)),
        _body("M", (90, 97), (74, 81), (98, 105)),
        _body("L", (97, 104), (81, 88), (105, 112)),
        _body("XL", (104, 114), (88, 98), (112, 120)),
        _body("XXL", (114, 124), (98, 108), (120, 128)),
        _body("0X", (112, 119), (101.5, 108.5), (122.5, 129.5)),
        _body("1X", (119, 126), (108.5, 115.5), (129.5, 136.5)),
        _body("2X", (126, 133), (115.5, 124), (136.5, 145)),
        _body("3X", (133, 140), (124, 134), (145, 155)),
        _body("4X", (140, 147), (134, 144), (155, 165)),
    )
    adidas_men_tops = (
        _body("XS", (83, 86), (71, 74), (82, 85)),
        _body("S", (87, 92), (75, 80), (86, 91)),
        _body("M", (93, 100), (81, 88), (92, 99)),
        _body("L", (101, 108), (89, 96), (100, 107)),
        _body("XL", (109, 118), (97, 106), (108, 116)),
        _body("2XL", (119, 130), (107, 119), (117, 125)),
        _body("3XL", (131, 142), (120, 132), (126, 135)),
    )
    adidas_women_tops = (
        _body("2XS", (73, 76), (57, 60), (82, 85)),
        _body("XS", (77, 82), (61, 66), (86, 91)),
        _body("S", (83, 88), (67, 72), (92, 97)),
        _body("M", (89, 94), (73, 78), (98, 103)),
        _body("L", (95, 101), (79, 85), (104, 110)),
        _body("XL", (102, 109), (86, 94), (111, 117)),
        _body("2XL", (110, 118), (95, 104), (118, 125)),
    )
    adidas_men_pants = (
        _body("26 (XS)", None, (71.5, 74), (82.5, 85)),
        _body("28 (XS-S)", None, (74.5, 77), (85.5, 88)),
        _body("30 (S)", None, (77.5, 80), (88.5, 91)),
        _body("32 (S-M)", None, (80.5, 84), (91.5, 95)),
        _body("34 (M)", None, (84.5, 88), (95.5, 99)),
        _body("36 (M-L)", None, (88.5, 92), (99.5, 103)),
        _body("38 (L)", None, (92.5, 96), (103.5, 107)),
        _body("40 (L-XL)", None, (96.5, 101), (107.5, 111.5)),
        _body("42 (XL)", None, (101.5, 106), (112, 116)),
        _body("44 (XL-2XL)", None, (106.5, 112.5), (116.5, 120.5)),
        _body("46 (2XL)", None, (113, 119), (121, 125)),
        _body("48 (2XL-3XL)", None, (119.5, 125.5), (125.5, 130)),
        _body("50 (3XL)", None, (126, 132), (130.5, 135)),
    )
    adidas_women_pants = (
        _body("2XS", None, (57, 60), (82, 85)),
        _body("XS", None, (61, 66), (86, 91)),
        _body("S", None, (67, 72), (92, 97)),
        _body("M", None, (73, 78), (98, 103)),
        _body("L", None, (79, 85), (104, 110)),
        _body("XL", None, (86, 94), (111, 117)),
        _body("2XL", None, (95, 104), (118, 125)),
    )
    puma_men = (
        _body("XXS", (73, 80), (60, 67), (72, 79)),
        _body("XS", (81, 88), (68, 75), (80, 87)),
        _body("S", (89, 96), (76, 83), (88, 95)),
        _body("M", (97, 104), (84, 91), (96, 103)),
        _body("L", (105, 113), (92, 100), (104, 112)),
        _body("XL", (114, 123), (101, 110), (113, 122)),
        _body("2XL", (124, 133), (111, 121), (123, 132)),
        _body("3XL", (134, 143), (122, 132), (133, 142)),
        _body("4XL", (144, 153), (133, 143), (143, 152)),
    )
    puma_women = (
        _body("XXS", (75, 79), (59, 63), (83, 87)),
        _body("XS", (80, 84), (64, 68), (88, 92)),
        _body("S", (85, 90), (69, 74), (93, 98)),
        _body("M", (91, 98), (75, 82), (99, 106)),
        _body("L", (99, 106), (83, 90), (107, 114)),
        _body("XL", (107, 114), (91, 99), (115, 122)),
        _body("2XL", (115, 122), (100, 108), (123, 130)),
        _body("3XL", (123, 130), (109, 117), (131, 138)),
    )
    hm_men_tops = (
        _body("XS", (78, 86), (66, 74), (85.5, 91.5)),
        _body("S", (86, 94), (74, 82), (91.5, 97.5)),
        _body("M", (94, 102), (82, 90), (97.5, 103.5)),
        _body("L", (102, 110), (90, 98.5), (103.5, 109.5)),
        _body("XL", (110, 118), (98.5, 107.5), (109.5, 115.5)),
        _body("XXL", (118, 126), (107.5, 116.5), (115.5, 121.5)),
        _body("3XL", (126, 134), (116.5, 125.5), (121.5, 127.5)),
    )
    hm_men_pants = tuple(
        (label, tuple(measure for measure in measures if measure[0] != "chest"))
        for label, measures in hm_men_tops
    )
    hm_men_shoes = (
        _point("UK 5 / EUR 38", 24.3),
        _point("UK 6 / EUR 39", 25.0),
        _point("UK 6.5 / EUR 40", 25.6),
        _point("UK 7.5 / EUR 41", 26.3),
        _point("UK 8 / EUR 42", 26.9),
        _point("UK 9 / EUR 43", 27.6),
        _point("UK 9.5 / EUR 44", 28.3),
        _point("UK 10.5 / EUR 45", 29.0),
        _point("UK 11 / EUR 46", 29.5),
        _point("UK 12 / EUR 47", 30.0),
    )
    asics_men_pants = (
        _body("XS", None, (67.31, 74.93), (78.74, 87.63)),
        _body("S", None, (74.93, 82.55), (87.63, 95.25)),
        _body("M", None, (82.55, 91.44), (95.25, 102.87)),
        _body("L", None, (91.44, 100.33), (102.87, 110.49)),
        _body("XL", None, (100.33, 110.49), (110.49, 119.38)),
        _body("2XL", None, (110.49, 123.19), (119.38, 128.27)),
        _body("3XL", None, (123.19, 134.62), (128.27, 138.43)),
    )
    asics_women_pants = (
        _body("2XS", None, (52.07, 58.42), (76.20, 82.55)),
        _body("XS", None, (58.42, 64.77), (82.55, 88.90)),
        _body("S", None, (64.77, 72.39), (88.90, 96.52)),
        _body("M", None, (72.39, 78.74), (96.52, 102.87)),
        _body("L", None, (78.74, 87.63), (102.87, 110.49)),
        _body("XL", None, (87.63, 96.52), (110.49, 119.38)),
        _body("2XL", None, (96.52, 106.68), (119.38, 127.00)),
    )
    puma_url = "https://au.puma.com/au/en/help/size-guide"
    hm_women_url = "https://id.hm.com/en/pages/size-guide-women"
    hm_men_url = "https://ae.hm.com/en/fragments/pdp/size-guide/size-guide-men"
    charts = [
        OfficialChart("Nike", "tops", "women", "US", "https://www.nike.com/size-fit/womens-tops-alpha", nike_women_tops),
        *_nike_extra_charts(),
        OfficialChart("Adidas", "tops", "men", "US", "https://www.adidas.com/us/help/size_charts/men-shirts_tops", adidas_men_tops),
        OfficialChart("Adidas", "tops", "women", "US", "https://www.adidas.com/us/help/size_charts/women-shirts_tops", adidas_women_tops),
        OfficialChart("Adidas", "pants", "men", "US", "https://www.adidas.com/us/help/size_charts/men-pants_shorts", adidas_men_pants),
        OfficialChart("Adidas", "pants", "women", "US", "https://www.adidas.com/us/help/size_charts/women-pants_shorts", adidas_women_pants),
        OfficialChart(
            "Adidas",
            "dress",
            "women",
            "US",
            "https://www.adidas.com/us/help/size_charts/women-shirts_tops",
            adidas_women_tops,
        ),
        *_adidas_shoes(),
        OfficialChart("H&M", "tops", "women", "ID", hm_women_url, _hm_women()),
        OfficialChart("H&M", "pants", "women", "ID", hm_women_url, tuple(
            (label, tuple(measure for measure in measures if measure[0] != "chest"))
            for label, measures in _hm_women()
        )),
        OfficialChart("H&M", "dress", "women", "ID", hm_women_url, _hm_women()),
        OfficialChart("H&M", "tops", "men", "AE", hm_men_url, hm_men_tops),
        OfficialChart("H&M", "pants", "men", "AE", hm_men_url, hm_men_pants),
        OfficialChart("H&M", "shoes", "men", "AE", hm_men_url, hm_men_shoes),
        _hm_women_shoes(),
        OfficialChart("Puma", "tops", "men", "AU", puma_url, puma_men),
        OfficialChart("Puma", "pants", "men", "AU", puma_url, tuple(
            (label, tuple(measure for measure in measures if measure[0] != "chest"))
            for label, measures in puma_men
        )),
        OfficialChart("Puma", "tops", "women", "AU", puma_url, puma_women),
        OfficialChart("Puma", "pants", "women", "AU", puma_url, tuple(
            (label, tuple(measure for measure in measures if measure[0] != "chest"))
            for label, measures in puma_women
        )),
        OfficialChart("Puma", "dress", "women", "AU", puma_url, puma_women),
        *_puma_shoes(),
        *_new_balance_apparel(),
        *_new_balance_shoes(),
        OfficialChart("ASICS", "pants", "men", "US", "https://www.asics.com/us/en-us/aligned-size-charts/", asics_men_pants),
        OfficialChart("ASICS", "pants", "women", "US", "https://www.asics.com/us/en-us/aligned-size-charts/", asics_women_pants),
        *_asics_nz_charts(),
        *_levis_charts(),
        *_uniqlo_jp_charts(),
        *_cos_charts(),
        *_zara_garment_charts(),
        *_adult_shoe_charts(),
        *_thai_charts(),
        *_muji_charts(),
        *_gu_charts(),
        *_gap_charts(),
        *_decathlon_charts(),
        *_lacoste_charts(),
    ]
    return tuple(charts)


def _drop_measure(rows, key: str):
    return tuple(
        (label, tuple(measure for measure in measures if measure[0] != key))
        for label, measures in rows
    )


def _thai_charts() -> list[OfficialChart]:
    cheer_chest_inches = (
        ("XS", 34), ("S", 36), ("M", 38), ("L", 40), ("XL", 42),
        ("2L", 44), ("3L", 46), ("5L", 50), ("7L", 54),
    )
    cheer_rows = tuple(
        (size, (("chest", *_inches_point(chest)),))
        for size, chest in cheer_chest_inches
    )
    khya_ranges = (("S", 21, 23), ("M", 23, 25), ("L", 25, 27), ("XL", 27, 29))
    khya_rows = tuple(
        (size, (("foot_length", low, high),))
        for size, low, high in khya_ranges
    )
    return [
        OfficialChart("Warrix", "tops", "unisex", "TH", WARRIX_CHEER, cheer_rows,
                      measurement_type="garment"),
        OfficialChart("Nanyang", "shoes", "unisex", "TH", NANYANG_KHYA, khya_rows),
    ]


def _adult_shoe_charts() -> list[OfficialChart]:
    """Nominal cm sizes, not insole lengths. GU rows only apply to the cited models."""
    muji = (
        (22, 4, 5), (22.5, 4.5, 5.5), (23, 5, 6), (23.5, 5.5, 6.5),
        (24, 6, 7), (24.5, 6.5, 7.5), (25, 7, 8), (25.5, 7.5, 8.5),
        (26, 8, 9), (26.5, 8.5, 9.5), (27, 9, 10), (27.5, 9.5, 10.5),
        (28, 10, 11), (28.5, 10.5, 11.5), (29, 11, 12),
    )
    return [
        OfficialChart("MUJI", "shoes", "men", "US", MUJI_US,
                      tuple(_point(f"US {_label(m)}", cm) for cm, m, _ in muji)),
        OfficialChart("MUJI", "shoes", "women", "US", MUJI_US,
                      tuple(_point(f"US {_label(w)}", cm) for cm, _, w in muji)),
        # Japan Shoe Size column in GU US product charts.
        OfficialChart("GU", "shoes", "men", "US", GU_HIGH_TOP, (
            _point("US 7", 25), _point("US 8", 26), _point("US 9", 27),
            _point("US 10", 28), _point("US 11", 29),
        )),
        OfficialChart("GU", "shoes", "women", "US", GU_OXFORD, (
            _point("US 5.5", 22.5), _point("US 6.5", 23.5), _point("US 7.5", 24.5),
            _point("US 8", 25), _point("US 8.5", 25.5),
        )),
        # Gap Japan explicitly jumps from 24 to 26 cm in the men's table.
        OfficialChart("Gap", "shoes", "men", "JP", GAP_JP, (
            _point("Gap 6", 23), _point("Gap 7", 24), _point("Gap 8", 26),
            _point("Gap 9", 27), _point("Gap 10", 28), _point("Gap 11", 28.5),
            _point("Gap 12", 29.5), _point("Gap 13", 30.5),
        )),
        OfficialChart("Gap", "shoes", "women", "JP", GAP_JP, (
            _point("Gap 5", 22), _point("Gap 6", 23), _point("Gap 7", 24),
            _point("Gap 8", 25), _point("Gap 9", 26), _point("Gap 10", 27),
        )),
    ]


def _muji_charts() -> list[OfficialChart]:
    """Body (nude) centimetres from MUJI's Japanese FAQ, 2022 autumn/winter table."""
    men_url = (
        "https://faq.muji.com/"
        "%E7%B4%B3%E5%A3%AB%E3%82%A6%E3%82%A7%E3%82%A2%E3%83%BB%E3%82%A4%E3%83%B3%E3%83%8A%E3%83%BC"
        "%E3%83%BB%E3%83%9B%E3%83%BC%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA"
        "-65efb5484441d000233543ab"
    )
    women_url = (
        "https://faq.muji.com/"
        "%E5%A9%A6%E4%BA%BA%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA"
        "-65efa1696084160025ad6786"
    )
    men = (
        _measure_row("XS", ("height", 155, 163), ("chest", 76, 84), ("waist", 64, 72), ("hip", 78, 86)),
        _measure_row("S", ("height", 160, 168), ("chest", 80, 88), ("waist", 68, 76), ("hip", 82, 90)),
        _measure_row("M", ("height", 166, 174), ("chest", 88, 96), ("waist", 76, 84), ("hip", 90, 98)),
        _measure_row("L", ("height", 172, 180), ("chest", 96, 104), ("waist", 84, 92), ("hip", 98, 106)),
        _measure_row("XL", ("height", 178, 186), ("chest", 104, 112), ("waist", 92, 100), ("hip", 106, 114)),
        _measure_row("XXL", ("height", 180, 188), ("chest", 112, 120), ("waist", 100, 108), ("hip", 114, 122)),
    )
    women = (
        _measure_row("XS", ("height", 149, 153), ("chest", 73, 77), ("waist", 56, 60), ("hip", 81, 85)),
        _measure_row("S", ("height", 151, 157), ("chest", 75, 81), ("waist", 58, 64), ("hip", 83, 89)),
        _measure_row("M", ("height", 155, 161), ("chest", 80, 86), ("waist", 63, 69), ("hip", 88, 94)),
        _measure_row("L", ("height", 159, 165), ("chest", 85, 91), ("waist", 68, 74), ("hip", 93, 99)),
        _measure_row("XL", ("height", 163, 169), ("chest", 90, 96), ("waist", 73, 79), ("hip", 98, 104)),
        _measure_row("XXL", ("height", 167, 173), ("chest", 95, 101), ("waist", 78, 84), ("hip", 103, 109)),
    )
    return [
        OfficialChart("MUJI", "tops", "men", "JP", men_url, men),
        OfficialChart("MUJI", "pants", "men", "JP", men_url, _drop_measure(men, "chest")),
        OfficialChart("MUJI", "tops", "women", "JP", women_url, women),
        OfficialChart("MUJI", "pants", "women", "JP", women_url, _drop_measure(women, "chest")),
        OfficialChart("MUJI", "dress", "women", "JP", women_url, women),
    ]


def _gu_charts() -> list[OfficialChart]:
    """GU Japan nude dimensions. Men's pants use the 2026 autumn/winter waist table."""
    men_url = "https://www.gu-global.com/jp/ja/size/dimension_men.html"
    women_url = "https://www.gu-global.com/jp/ja/size/dimension_women.html"
    pants_url = "https://faq.gu-global.com/articles/Knowledge/100001846/"
    men_tops = (
        _measure_row("XS", ("height", 155, 165), ("chest", 76, 84), ("waist", 64, 72)),
        _measure_row("S", ("height", 155, 165), ("chest", 80, 88), ("waist", 68, 76)),
        _measure_row("M", ("height", 165, 175), ("chest", 88, 96), ("waist", 76, 84)),
        _measure_row("L", ("height", 175, 185), ("chest", 96, 104), ("waist", 84, 92)),
        _measure_row("XL", ("height", 175, 185), ("chest", 104, 112), ("waist", 92, 100)),
        _measure_row("XXL", ("height", 175, 185), ("chest", 112, 120), ("waist", 100, 108)),
        _measure_row("3XL", ("height", 175, 185), ("chest", 120, 128), ("waist", 108, 116)),
    )
    men_pants = (
        _measure_row("XS", ("waist", 66, 71)),
        _measure_row("S", ("waist", 71, 76)),
        _measure_row("M", ("waist", 76, 81)),
        _measure_row("L", ("waist", 81, 86)),
        _measure_row("XL", ("waist", 86, 91)),
        _measure_row("XXL", ("waist", 91, 99)),
        _measure_row("3XL", ("waist", 99, 107)),
    )
    women = (
        _measure_row("XS", ("height", 149, 156), ("chest", 70, 75), ("waist", 54, 59), ("hip", 77, 81)),
        _measure_row("S", ("height", 155, 164), ("chest", 75, 80), ("waist", 59, 63), ("hip", 81, 85)),
        _measure_row("M", ("height", 155, 164), ("chest", 80, 85), ("waist", 63, 67), ("hip", 85, 89)),
        _measure_row("L", ("height", 159, 166), ("chest", 85, 90), ("waist", 67, 71), ("hip", 89, 93)),
        _measure_row("XL", ("height", 159, 166), ("chest", 90, 96), ("waist", 71, 77), ("hip", 93, 98)),
        _measure_row("XXL", ("height", 159, 166), ("chest", 96, 102), ("waist", 77, 83), ("hip", 98, 103)),
        _measure_row("3XL", ("height", 159, 166), ("chest", 102, 110), ("waist", 83, 90), ("hip", 103, 110)),
    )
    return [
        OfficialChart("GU", "tops", "men", "JP", men_url, men_tops),
        OfficialChart("GU", "pants", "men", "JP", pants_url, men_pants),
        OfficialChart("GU", "tops", "women", "JP", women_url, women),
        OfficialChart("GU", "pants", "women", "JP", women_url, _drop_measure(women, "chest")),
        OfficialChart("GU", "dress", "women", "JP", women_url, women),
    ]


def _gap_charts() -> list[OfficialChart]:
    """Centimetre columns printed on the Gap UK size guide, not converted here."""
    url = "https://www.gap.co.uk/size-guide"
    men_tops = (
        _measure_row("XS", ("chest", 89, 91)),
        _measure_row("S", ("chest", 94, 97)),
        _measure_row("M", ("chest", 99, 104)),
        _measure_row("L", ("chest", 107, 112)),
        _measure_row("XL", ("chest", 114, 122)),
        _measure_row("XXL", ("chest", 124, 132)),
        _measure_row("XXXL", ("chest", 140, 140)),
    )
    men_pants = (
        _measure_row("XS", ("waist", 71, 74)),
        _measure_row("S", ("waist", 76, 79)),
        _measure_row("M", ("waist", 81, 86)),
        _measure_row("L", ("waist", 89, 94)),
        _measure_row("XL", ("waist", 97, 104)),
        _measure_row("XXL", ("waist", 107, 114)),
    )
    women = (
        _measure_row("XXS", ("chest", 79, 79), ("waist", 62, 62), ("hip", 86, 86)),
        _measure_row("XS", ("chest", 81, 84), ("waist", 65, 67), ("hip", 89, 91)),
        _measure_row("S", ("chest", 86, 89), ("waist", 70, 72), ("hip", 94, 96.5)),
        _measure_row("M", ("chest", 91, 94), ("waist", 75, 77.5), ("hip", 99, 102)),
        _measure_row("L", ("chest", 96.5, 102), ("waist", 81, 85), ("hip", 105, 109)),
        _measure_row("XL", ("chest", 107, 109), ("waist", 90, 95), ("hip", 114, 119)),
        _measure_row("XXL", ("chest", 114, 119), ("waist", 100, 105), ("hip", 124, 129.5)),
    )
    return [
        OfficialChart("Gap", "tops", "men", "UK", url, men_tops),
        OfficialChart("Gap", "pants", "men", "UK", url, men_pants),
        OfficialChart("Gap", "tops", "women", "UK", url, women),
        OfficialChart("Gap", "pants", "women", "UK", url, _drop_measure(women, "chest")),
        OfficialChart("Gap", "dress", "women", "UK", url, women),
    ]


def _inch_measures(label: str, **ranges: tuple[float, float]):
    measures = tuple(
        (key, *_inches(low, high))
        for key in ("chest", "waist", "hip")
        if (pair := ranges.get(key)) is not None
        for low, high in [pair]
    )
    return (label, measures)


def _eu_foot_rows(pairs: tuple[tuple[float, float], ...]):
    seen = set()
    rows = []
    for eu_size, centimeters in pairs:
        label = f"EU {_label(eu_size)}"
        if label in seen:
            continue
        seen.add(label)
        rows.append(_point(label, centimeters))
    return tuple(rows)


def _decathlon_charts() -> list[OfficialChart]:
    """Decathlon US size guide. Apparel inches are converted; shoe cm is copied as printed."""
    url = "https://www.decathlon.com/pages/size-guides"
    men_tops = (
        _inch_measures("XS", chest=(33.1, 34.3), waist=(27.6, 28.7)),
        _inch_measures("S", chest=(34.6, 35.8), waist=(29.1, 30.3)),
        _inch_measures("M", chest=(36.2, 37.4), waist=(30.7, 31.9)),
        _inch_measures("L", chest=(37.8, 40.6), waist=(32.3, 35.0)),
        _inch_measures("XL", chest=(40.9, 44.5), waist=(35.4, 39.4)),
        _inch_measures("2XL", chest=(44.9, 48.4), waist=(39.8, 43.7)),
        _inch_measures("3XL", chest=(48.8, 53.1), waist=(44.1, 48.4)),
    )
    men_pants = (
        _inch_measures("XS", waist=(26.0, 28.0), hip=(31.5, 33.5)),
        _inch_measures("S", waist=(28.3, 30.3), hip=(33.9, 35.8)),
        _inch_measures("M", waist=(30.7, 32.7), hip=(36.2, 38.2)),
        _inch_measures("L", waist=(33.1, 35.0), hip=(38.6, 40.9)),
        _inch_measures("XL", waist=(35.4, 38.2), hip=(41.3, 43.7)),
        _inch_measures("2XL", waist=(38.6, 41.3), hip=(44.1, 46.5)),
        _inch_measures("3XL", waist=(41.7, 44.5), hip=(46.9, 49.6)),
    )
    women_tops = (
        _inch_measures("2XS", chest=(31.5, 32.7), waist=(22.8, 24.4)),
        _inch_measures("XS", chest=(33.1, 34.3), waist=(24.4, 25.6)),
        _inch_measures("S", chest=(34.6, 35.8), waist=(26.0, 27.2)),
        _inch_measures("M", chest=(36.2, 37.4), waist=(27.6, 28.7)),
        _inch_measures("L", chest=(37.8, 40.6), waist=(29.1, 33.1)),
        _inch_measures("XL", chest=(40.9, 44.5), waist=(33.5, 37.8)),
        _inch_measures("2XL", chest=(44.9, 48.4), waist=(38.2, 42.5)),
    )
    women_pants = (
        _inch_measures("2XS", waist=(23.6, 24.8), hip=(31.1, 33.5)),
        _inch_measures("XS", waist=(25.2, 26.8), hip=(33.5, 35.4)),
        _inch_measures("S", waist=(27.2, 28.7), hip=(35.4, 37.8)),
        _inch_measures("M", waist=(29.1, 31.1), hip=(37.8, 40.2)),
        _inch_measures("L", waist=(31.5, 33.9), hip=(40.2, 42.5)),
        _inch_measures("XL", waist=(34.3, 36.6), hip=(42.5, 44.9)),
        _inch_measures("2XL", waist=(37.0, 39.4), hip=(44.9, 47.2)),
    )
    men_shoes = _eu_foot_rows((
        (38.5, 24.5), (39, 24.5), (39.5, 25), (40, 25.5), (40.5, 25.5),
        (41, 26), (41.5, 26.5), (42, 26.5), (42.5, 27), (43, 27.5),
        (43.5, 27.5), (44, 28), (44.5, 28.5), (45, 28.5), (45.5, 29),
        (46, 29.5), (46.5, 29.5),
    ))
    women_shoes = _eu_foot_rows((
        (34, 20.8), (34.5, 21.3), (35, 22), (35.5, 22.5), (36, 22.5),
        (36.5, 23), (37, 23.5), (38, 24), (38.5, 24.5), (39, 24.5),
        (39.5, 25), (40, 25.5), (40.5, 25.5), (41, 26), (41.5, 26.5),
        (42, 26.5),
    ))
    return [
        OfficialChart("Decathlon", "tops", "men", "US", url, men_tops),
        OfficialChart("Decathlon", "pants", "men", "US", url, men_pants),
        OfficialChart("Decathlon", "tops", "women", "US", url, women_tops),
        OfficialChart("Decathlon", "pants", "women", "US", url, women_pants),
        OfficialChart("Decathlon", "dress", "women", "US", url, women_tops),
        OfficialChart("Decathlon", "shoes", "men", "US", url, men_shoes),
        OfficialChart("Decathlon", "shoes", "women", "US", url, women_shoes),
    ]


def _lacoste_charts() -> list[OfficialChart]:
    """Centimetre rows printed on the Lacoste US size guide, next to the inch rows."""
    url = "https://www.lacoste.com/us/sizeguide"
    men = (
        _measure_row("XS", ("chest", 87, 87), ("waist", 73, 73)),
        _measure_row("S", ("chest", 90, 93), ("waist", 77, 81)),
        _measure_row("M", ("chest", 97, 101), ("waist", 85, 89)),
        _measure_row("L", ("chest", 105, 109), ("waist", 93, 97)),
        _measure_row("XL", ("chest", 113, 117), ("waist", 101, 106)),
        _measure_row("2XL", ("chest", 121, 125), ("waist", 111, 116)),
        _measure_row("3XL", ("chest", 129, 129), ("waist", 121, 121)),
        _measure_row("4XL", ("chest", 134, 134), ("waist", 126, 126)),
        _measure_row("1XG", ("chest", 139, 139), ("waist", 131, 131)),
        _measure_row("2XG", ("chest", 144, 144), ("waist", 136, 136)),
    )
    women = (
        _measure_row("XS", ("chest", 78, 78), ("waist", 60, 60), ("hip", 86, 86)),
        _measure_row("S", ("chest", 82, 86), ("waist", 64, 68), ("hip", 90, 94)),
        _measure_row("M", ("chest", 90, 94), ("waist", 72, 76), ("hip", 98, 102)),
        _measure_row("L", ("chest", 98, 102), ("waist", 80, 84), ("hip", 106, 110)),
        _measure_row("XL", ("chest", 107, 112), ("waist", 89, 94), ("hip", 115, 120)),
    )
    men_shoes = (
        _point("US 7", 24.6), _point("US 7.5", 25.1), _point("US 8", 25.4),
        _point("US 8.5", 25.8), _point("US 9", 26.5), _point("US 9.5", 26.7),
        _point("US 10", 27.1), _point("US 10.5", 27.8), _point("US 11", 28),
        _point("US 11.5", 28.5), _point("US 12", 29.1), _point("US 12.5", 29.4),
        _point("US 13", 30), _point("US 14", 30.5), _point("US 15", 31),
    )
    women_shoes = (
        _point("US 5", 22.7), _point("US 5.5", 22.9), _point("US 6", 23.8),
        _point("US 6.5", 24), _point("US 7", 24.3), _point("US 7.5", 25.1),
        _point("US 8", 25.4), _point("US 8.5", 25.6), _point("US 9", 25.8),
        _point("US 9.5", 26.3), _point("US 10", 26.7), _point("US 10.5", 27),
        _point("US 11", 27.4),
    )
    return [
        OfficialChart("Lacoste", "tops", "men", "US", url, men),
        OfficialChart("Lacoste", "pants", "men", "US", url, _drop_measure(men, "chest")),
        OfficialChart("Lacoste", "tops", "women", "US", url, women),
        OfficialChart("Lacoste", "pants", "women", "US", url, _drop_measure(women, "chest")),
        OfficialChart("Lacoste", "dress", "women", "US", url, women),
        OfficialChart("Lacoste", "shoes", "men", "US", url, men_shoes),
        OfficialChart("Lacoste", "shoes", "women", "US", url, women_shoes),
    ]
