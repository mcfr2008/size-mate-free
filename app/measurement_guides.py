"""Brand- and chart-aware measurement guide keys for the recommend form."""

from __future__ import annotations

from dataclasses import dataclass

from app.shoe_sources import SHOE_GUIDES


@dataclass(frozen=True)
class MeasurementGuideMeta:
    guide_id: str
    measurement_type: str
    field_labels: dict[str, str]
    match_note_key: str | None = None


def resolve_measurement_guide(
    *,
    brand_name: str,
    category: str,
    gender: str,
    measurement_type: str,
) -> MeasurementGuideMeta:
    if category == "shoes":
        guide_id = "foot_standard"
        if measurement_type == "garment":
            guide_id = "foot_garment_product"
        if brand_name == "Zara":
            guide_id = "foot_zara"
        elif brand_name in {"Nike", "Jordan"}:
            guide_id = "foot_nike"
        elif brand_name == "Adidas":
            guide_id = "foot_adidas"
        elif brand_name == "New Balance":
            guide_id = "foot_new_balance"
        elif brand_name == "ASICS":
            guide_id = "foot_asics"
        return MeasurementGuideMeta(
            guide_id=guide_id,
            measurement_type=measurement_type,
            field_labels={},
            match_note_key="matchNoteFoot" if measurement_type == "body" else "matchNoteFootGarment",
        )

    if measurement_type == "garment":
        return MeasurementGuideMeta(
            guide_id="garment_zara",
            measurement_type="garment",
            field_labels=_body_field_labels(gender),
            match_note_key="matchNoteGarmentZara",
        )

    guide_id = "body_standard"
    field_labels = _body_field_labels(gender)

    if brand_name == "Nike" and gender == "women" and category in {"tops", "dress"}:
        guide_id = "body_nike_women"
        field_labels["chest"] = "bustLabel"
    elif brand_name == "Nike" and gender == "men" and category == "tops":
        guide_id = "body_nike_men_tops"
    elif brand_name == "Adidas":
        guide_id = "body_adidas"
    elif brand_name == "Uniqlo":
        guide_id = "body_uniqlo"
    elif brand_name == "Levi's" and category == "pants":
        guide_id = "body_levis_pants"
    elif brand_name == "H&M":
        guide_id = "body_hm"
    elif brand_name == "COS":
        guide_id = "body_cos"
    elif brand_name == "Zara":
        guide_id = "body_zara_fallback"
    elif brand_name == "ASICS" and gender == "women" and category == "tops":
        guide_id = "body_asics_women"
        field_labels["chest"] = "bustLabel"
    elif brand_name == "Puma":
        guide_id = "body_puma"

    return MeasurementGuideMeta(
        guide_id=guide_id,
        measurement_type=measurement_type,
        field_labels=field_labels,
        match_note_key="matchNoteBody",
    )


def _body_field_labels(gender: str) -> dict[str, str]:
    labels = {
        "height": "heightLabel",
        "chest": "chestLabel",
        "waist": "waistLabel",
        "hip": "hipLabel",
    }
    if gender == "women":
        labels["chest"] = "chestWomenLabel"
    return labels


def resolve_how_to_measure_url(*, brand_name: str, category: str, gender: str) -> str | None:
    """Official brand pages that explain how to measure (may differ from imported chart URL)."""
    if category == "shoes" and brand_name in SHOE_GUIDES:
        return SHOE_GUIDES[brand_name]["women" if gender == "women" else "men"]
    slot = (category, gender)
    nike: dict[tuple[str, str], str] = {
        ("tops", "women"): "https://www.nike.com/size-fit/womens-tops-alpha",
        ("tops", "men"): "https://www.nike.com/size-fit/mens_tops_alpha",
        ("tops", "unisex"): "https://www.nike.com/size-fit/mens_tops_alpha",
        ("pants", "women"): "https://www.nike.com/size-fit/womens-bottoms-alpha",
        ("pants", "men"): "https://www.nike.com/size-fit/mens_bottoms_alpha",
        ("dress", "women"): "https://www.nike.com/size-fit/womens-skirt-dress",
        ("shoes", "men"): "https://www.nike.com/size-fit/mens-footwear",
        ("shoes", "women"): "https://www.nike.com/size-fit/womens-footwear",
        ("shoes", "unisex"): "https://www.nike.com/size-fit/mens-footwear",
    }
    if brand_name in {"Nike", "Jordan"}:
        # A slot without its own page borrows the guide for the same category.
        by_category = {"tops": ("tops", "men"), "pants": ("pants", "men"), "dress": ("dress", "women")}
        return nike.get(slot) or nike.get(by_category.get(category, ("shoes", "men")))

    static: dict[str, str] = {
        "Uniqlo": "https://www.uniqlo.com/th/en/special-feature/measurement",
        "Adidas": "https://www.adidas.com/us/help/size_charts",
        "ASICS": "https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/",
        "New Balance": "https://www.newbalance.com/size-guide/",
        "Levi's": "https://www.levi.com/US/en_US/help/size-guide",
        "H&M": "https://www2.hm.com/en_us/customer-service/sizeguide.html",
        "COS": "https://www.cos.com/en/customer-service/size-guide",
        "Puma": "https://www.puma.com/us/en/help/size-charts",
        "Zara": "https://www.zara.com/th/en/help/size-guide",
        "MUJI": "https://faq.muji.com/%E5%A9%A6%E4%BA%BA%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efa1696084160025ad6786",
        "GU": "https://www.gu-global.com/jp/ja/size/dimension_men.html",
        "Gap": "https://www.gap.co.uk/size-guide",
        "Decathlon": "https://www.decathlon.com/pages/size-guides",
        "Lacoste": "https://www.lacoste.com/us/sizeguide",
    }
    return static.get(brand_name)


GUIDE_STEP_KEYS: dict[str, tuple[str, ...]] = {
    "body_standard": (
        "guideBodyStandard1",
        "guideBodyStandard2",
        "guideBodyStandard3",
    ),
    "body_nike_women": (
        "guideBodyNikeWomen1",
        "guideBodyNikeWomen2",
        "guideBodyNikeWomen3",
    ),
    "body_nike_men_tops": (
        "guideBodyNikeMen1",
        "guideBodyNikeMen2",
        "guideBodyStandard3",
    ),
    "body_adidas": (
        "guideBodyAdidas1",
        "guideBodyStandard2",
        "guideBodyStandard3",
    ),
    "body_uniqlo": (
        "guideBodyUniqlo1",
        "guideBodyUniqlo2",
        "guideBodyStandard3",
    ),
    "body_levis_pants": (
        "guideBodyLevis1",
        "guideBodyLevis2",
        "guideBodyStandard3",
    ),
    "body_hm": ("guideBodyHm1", "guideBodyStandard2", "guideBodyStandard3"),
    "body_cos": ("guideBodyCos1", "guideBodyStandard2", "guideBodyStandard3"),
    "body_zara_fallback": ("guideBodyZaraFallback1", "guideBodyStandard2"),
    "body_asics_women": (
        "guideBodyAsicsWomen1",
        "guideBodyNikeWomen2",
        "guideBodyStandard3",
    ),
    "body_puma": ("guideBodyPuma1", "guideBodyStandard2", "guideBodyStandard3"),
    "garment_zara": (
        "guideGarmentZara1",
        "guideGarmentZara2",
        "guideGarmentZara3",
    ),
    "foot_standard": ("guideFootStandard1", "guideFootStandard2"),
    "foot_garment_product": ("guideFootGarment1", "guideFootStandard2"),
    "foot_nike": ("guideFootNike1", "guideFootStandard2"),
    "foot_adidas": ("guideFootAdidas1", "guideFootStandard2"),
    "foot_new_balance": ("guideFootNewBalance1", "guideFootStandard2"),
    "foot_asics": ("guideFootAsics1", "guideFootStandard2"),
    "foot_zara": ("guideFootZara1", "guideFootZara2"),
    "foot_zara_product": ("guideFootZaraProduct1", "guideFootZara2"),
}