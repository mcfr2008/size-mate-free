"""Official brand size-chart URLs by category slot.

Links are brand-owned pages used for reference on the home page. Rows here do
not imply verified import into SizeMate unless the DB marks the slot verified.
"""

from __future__ import annotations

from typing import Any

from app.shoe_sources import GAP_JP, GU_HIGH_TOP, GU_OXFORD, MUJI_US
from app.thai_sources import NANYANG_KHYA, WARRIX_CHEER

CatalogRow = dict[str, Any]

CATALOG_SLOTS = (
    ("tops", "men"),
    ("tops", "women"),
    ("pants", "men"),
    ("pants", "women"),
    ("dress", "women"),
    ("shoes", "men"),
    ("shoes", "women"),
)
_SLOTS = CATALOG_SLOTS


def _rows(entries: tuple[tuple[str, str, str, str], ...]) -> list[CatalogRow]:
    return [
        {"category": category, "gender": gender, "region": region, "url": url}
        for category, gender, region, url in entries
    ]


def _hub(url: str, region: str = "INT") -> list[CatalogRow]:
    return [
        {"category": category, "gender": gender, "region": region, "url": url}
        for category, gender in _SLOTS
    ]


_RAW_BRAND_SOURCE_CATALOG: dict[str, list[CatalogRow]] = {
    "Warrix": _rows((
        ("tops", "men", "TH", WARRIX_CHEER),
        ("tops", "women", "TH", WARRIX_CHEER),
    )),
    "Nanyang": _rows((
        ("shoes", "men", "TH", NANYANG_KHYA),
        ("shoes", "women", "TH", NANYANG_KHYA),
    )),
    "Nike": _rows(
        (
            ("tops", "women", "US", "https://www.nike.com/size-fit/womens-tops-alpha"),
            ("tops", "women", "UK", "https://www.nike.com/gb/size-fit/womens-tops-alpha"),
            ("tops", "men", "US", "https://www.nike.com/size-fit/mens-tops-alpha"),
            ("pants", "men", "US", "https://www.nike.com/size-fit/mens-bottoms-alpha"),
            ("pants", "women", "US", "https://www.nike.com/size-fit/womens-bottoms-alpha"),
            ("dress", "women", "US", "https://www.nike.com/size-fit/womens-skirt-dress"),
            ("shoes", "men", "US", "https://www.nike.com/size-fit/mens-footwear"),
            ("shoes", "women", "US", "https://www.nike.com/size-fit/womens-footwear"),
        )
    ),
    "Adidas": _rows(
        (
            ("tops", "men", "US", "https://www.adidas.com/us/help/size_charts/men-shirts_tops"),
            ("tops", "women", "US", "https://www.adidas.com/us/help/size_charts/women-shirts_tops"),
            ("pants", "men", "US", "https://www.adidas.com/us/help/size_charts/men-pants_shorts"),
            ("pants", "women", "US", "https://www.adidas.com/us/help/size_charts/women-pants_shorts"),
            ("dress", "women", "US", "https://www.adidas.com/us/help/size_charts/women-dresses_skirts"),
            ("shoes", "men", "US", "https://www.adidas.com/us/help/size_charts/men-shoes"),
            ("shoes", "women", "US", "https://www.adidas.com/us/help/size_charts/women-shoes"),
        )
    ),
    "H&M": _rows(
        (
            ("tops", "women", "ID", "https://id.hm.com/en/pages/size-guide-women"),
            ("pants", "women", "ID", "https://id.hm.com/en/pages/size-guide-women"),
            ("dress", "women", "ID", "https://id.hm.com/en/pages/size-guide-women"),
            ("tops", "men", "AE", "https://ae.hm.com/en/fragments/pdp/size-guide/size-guide-men"),
            ("pants", "men", "AE", "https://ae.hm.com/en/fragments/pdp/size-guide/size-guide-men"),
            ("shoes", "men", "AE", "https://ae.hm.com/en/fragments/pdp/size-guide/size-guide-men"),
            ("shoes", "women", "ID", "https://id.hm.com/en/pages/size-guide-women"),
            ("tops", "women", "US", "https://www2.hm.com/en_us/customer-service/sizeguide.html"),
            ("tops", "men", "US", "https://www2.hm.com/en_us/customer-service/sizeguide.html"),
        )
    ),
    "Puma": _rows(
        (
            ("tops", "men", "AU", "https://au.puma.com/au/en/help/size-guide"),
            ("pants", "men", "AU", "https://au.puma.com/au/en/help/size-guide"),
            ("tops", "women", "AU", "https://au.puma.com/au/en/help/size-guide"),
            ("pants", "women", "AU", "https://au.puma.com/au/en/help/size-guide"),
            ("dress", "women", "AU", "https://au.puma.com/au/en/help/size-guide"),
            ("shoes", "men", "US", "https://us.puma.com/us/en/help/size-guide"),
            ("shoes", "women", "US", "https://us.puma.com/us/en/help/size-guide"),
            ("shoes", "men", "EU", "https://eu.puma.com/en/size-charts.html"),
        )
    ),
    "New Balance": _rows(
        (
            ("tops", "men", "ES", "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"),
            ("tops", "women", "ES", "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"),
            ("pants", "men", "ES", "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"),
            ("pants", "women", "ES", "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"),
            ("shoes", "men", "US", "https://www.newbalance.com/size-guide.html"),
            ("shoes", "women", "US", "https://www.newbalance.com/size-guide.html"),
            ("dress", "women", "ES", "https://www.newbalance.com/es/customercare-sizeguide-apparel.html"),
        )
    ),
    "ASICS": _rows(
        (
            ("tops", "men", "NZ", "https://www.asics.com/nz/en-nz/size-guide"),
            ("tops", "women", "NZ", "https://www.asics.com/nz/en-nz/size-guide"),
            ("pants", "men", "US", "https://www.asics.com/us/en-us/aligned-size-charts/"),
            ("pants", "women", "US", "https://www.asics.com/us/en-us/aligned-size-charts/"),
            ("shoes", "men", "NZ", "https://www.asics.com/nz/en-nz/size-guide"),
            ("shoes", "women", "NZ", "https://www.asics.com/nz/en-nz/size-guide"),
            ("dress", "women", "NZ", "https://www.asics.com/nz/en-nz/size-guide"),
        )
    ),
    "Levi's": _rows(
        (
            ("tops", "men", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
            ("tops", "women", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
            ("pants", "men", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
            ("pants", "women", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
            ("shoes", "men", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
            ("shoes", "women", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
            ("dress", "women", "US", "https://www.levi.com/US/en_US/info/sizeguide"),
        )
    ),
    "Uniqlo": _rows(
        (
            ("tops", "men", "JP", "https://www.uniqlo.com/jp/ja/size/dimension_men.html"),
            ("tops", "women", "JP", "https://www.uniqlo.com/jp/ja/size/dimension_women.html"),
            ("pants", "men", "JP", "https://www.uniqlo.com/jp/ja/size/dimension_men.html"),
            ("pants", "women", "JP", "https://www.uniqlo.com/jp/ja/size/dimension_women.html"),
            ("dress", "women", "JP", "https://www.uniqlo.com/jp/ja/size/dimension_women.html"),
            ("shoes", "men", "JP", "https://www.uniqlo.com/jp/ja/size/451108_size.html"),
            ("shoes", "women", "JP", "https://www.uniqlo.com/jp/ja/size/451108_size.html"),
        )
    ),
    "Zara": _rows(
        (
            (
                "tops",
                "men",
                "TH",
                "https://www.zara.com/th/en/basic-medium-weight-t-shirt--02-p01887411.html",
            ),
            (
                "tops",
                "women",
                "TH",
                "https://www.zara.com/th/en/fitted-cotton-t-shirt-p06145101.html",
            ),
            (
                "pants",
                "men",
                "TH",
                "https://www.zara.com/th/en/relaxed-fit-pleated-trousers-p05070805.html",
            ),
            (
                "pants",
                "women",
                "TH",
                "https://www.zara.com/th/en/woman-trousers-l1335.html",
            ),
            (
                "dress",
                "women",
                "TH",
                "https://www.zara.com/th/en/long-satin-dress-p07871061.html",
            ),
            (
                "shoes",
                "men",
                "TH",
                "https://www.zara.com/th/en/leather-shoes-p12481820.html",
            ),
            (
                "shoes",
                "women",
                "TH",
                "https://www.zara.com/th/en/bow-heeled-shoes-p13237810.html",
            ),
        )
    ),
    "MUJI": _rows(
        (
            ("shoes", "men", "US", MUJI_US),
            ("shoes", "women", "US", MUJI_US),
            (
                "tops",
                "men",
                "JP",
                "https://faq.muji.com/%E7%B4%B3%E5%A3%AB%E3%82%A6%E3%82%A7%E3%82%A2%E3%83%BB%E3%82%A4%E3%83%B3%E3%83%8A%E3%83%BC%E3%83%BB%E3%83%9B%E3%83%BC%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efb5484441d000233543ab",
            ),
            (
                "tops",
                "women",
                "JP",
                "https://faq.muji.com/%E5%A9%A6%E4%BA%BA%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efa1696084160025ad6786",
            ),
            (
                "pants",
                "men",
                "JP",
                "https://faq.muji.com/%E7%B4%B3%E5%A3%AB%E3%82%A6%E3%82%A7%E3%82%A2%E3%83%BB%E3%82%A4%E3%83%B3%E3%83%8A%E3%83%BC%E3%83%BB%E3%83%9B%E3%83%BC%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efb5484441d000233543ab",
            ),
            (
                "pants",
                "women",
                "JP",
                "https://faq.muji.com/%E5%A9%A6%E4%BA%BA%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efa1696084160025ad6786",
            ),
            (
                "dress",
                "women",
                "JP",
                "https://faq.muji.com/%E5%A9%A6%E4%BA%BA%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efa1696084160025ad6786",
            ),
        )
    ),
    "GU": _rows(
        (
            ("shoes", "men", "US", GU_HIGH_TOP),
            ("shoes", "women", "US", GU_OXFORD),
            ("tops", "men", "JP", "https://www.gu-global.com/jp/ja/size/dimension_men.html"),
            ("tops", "women", "JP", "https://www.gu-global.com/jp/ja/size/dimension_women.html"),
            ("pants", "men", "JP", "https://faq.gu-global.com/articles/Knowledge/100001846/"),
            ("pants", "women", "JP", "https://www.gu-global.com/jp/ja/size/dimension_women.html"),
            ("dress", "women", "JP", "https://www.gu-global.com/jp/ja/size/dimension_women.html"),
        )
    ),
    "Decathlon": _hub("https://www.decathlon.com/pages/size-guides", "US"),
    "Lacoste": _hub("https://www.lacoste.com/us/sizeguide", "US"),
    "Gap": _rows(
        (
            ("shoes", "men", "JP", GAP_JP),
            ("shoes", "women", "JP", GAP_JP),
            ("tops", "men", "UK", "https://www.gap.co.uk/size-guide"),
            ("tops", "women", "UK", "https://www.gap.co.uk/size-guide"),
            ("pants", "men", "UK", "https://www.gap.co.uk/size-guide"),
            ("pants", "women", "UK", "https://www.gap.co.uk/size-guide"),
            ("dress", "women", "UK", "https://www.gap.co.uk/size-guide"),
        )
    ),
    "COS": _rows(
        (
            ("tops", "men", "JP", "https://www.cos.com/ja-jp/customer-service/size-guide"),
            ("tops", "women", "JP", "https://www.cos.com/ja-jp/customer-service/size-guide"),
            ("pants", "men", "JP", "https://www.cos.com/ja-jp/customer-service/size-guide"),
            ("pants", "women", "JP", "https://www.cos.com/ja-jp/customer-service/size-guide"),
            ("dress", "women", "JP", "https://www.cos.com/ja-jp/customer-service/size-guide"),
            ("shoes", "women", "TH", "https://th.cos.com/th_en/size-guide-see"),
            ("shoes", "men", "AE", "https://ae.cos.com/en/fragments/pdp/size-guide/size-guide-men"),
        )
    ),
}

_BRAND_SLOT_FALLBACK: dict[str, tuple[str, str]] = {
    "Warrix": ("TH", "https://www.warrix.co.th/"),
    "Nanyang": ("TH", "https://nanyang.co.th/"),
    "Nike": ("US", "https://www.nike.com/size-fit"),
    "Adidas": ("US", "https://www.adidas.com/us/help/size_charts"),
    "H&M": ("US", "https://www2.hm.com/en_us/customer-service/sizeguide.html"),
    "Puma": ("US", "https://us.puma.com/us/en/help/size-guide"),
    "New Balance": ("US", "https://www.newbalance.com/sizechart-apparel.html"),
    "ASICS": ("US", "https://www.asics.com/us/en-us/aligned-size-charts/"),
    "Levi's": ("US", "https://www.levi.com/US/en_US/info/sizeguide"),
    "Uniqlo": ("JP", "https://www.uniqlo.com/jp/ja/size/dimension_men.html"),
    "Zara": ("TH", "https://www.zara.com/th/en/help-center/MySize"),
    "COS": ("JP", "https://www.cos.com/ja-jp/customer-service/size-guide"),
    "MUJI": ("JP", "https://www.muji.com/jp/ja/store"),
    "GU": ("JP", "https://www.gu-global.com/jp/ja/size/dimension_men.html"),
    "Gap": ("UK", "https://www.gap.co.uk/size-guide"),
    "Decathlon": ("US", "https://www.decathlon.com/pages/size-guides"),
    "Lacoste": ("US", "https://www.lacoste.com/us/sizeguide"),
}


def _ensure_slot_coverage(brand: str, rows: list[CatalogRow]) -> list[CatalogRow]:
    present = {(row["category"], row["gender"]) for row in rows}
    missing = [slot for slot in _SLOTS if slot not in present]
    if not missing:
        return rows
    region, url = _BRAND_SLOT_FALLBACK.get(brand, ("INT", rows[0]["url"] if rows else ""))
    filled = list(rows)
    for category, gender in missing:
        filled.append({"category": category, "gender": gender, "region": region, "url": url})
    return filled


BRAND_SOURCE_CATALOG: dict[str, list[CatalogRow]] = {
    brand: _ensure_slot_coverage(brand, rows) for brand, rows in _RAW_BRAND_SOURCE_CATALOG.items()
}


def catalog_entries(brand_name: str) -> list[CatalogRow]:
    return list(BRAND_SOURCE_CATALOG.get(brand_name, []))


def catalog_slot_keys(brand_name: str) -> set[tuple[str, str]]:
    return {(entry["category"], entry["gender"]) for entry in catalog_entries(brand_name)}


def catalog_link_count(brand_name: str) -> int:
    return len(catalog_entries(brand_name))