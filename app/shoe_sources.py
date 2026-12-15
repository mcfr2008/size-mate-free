"""Adult shoe size references shared by the importer, catalog and sizing guide."""

MUJI_US = "https://www.muji.us/pages/apparel-size-chart"
GAP_JP = (
    "https://www.gap.co.jp/customerservice/topic/"
    "?cid=guide-size&csid=contact-us-section-gap&fid=customerServiceContentGap"
)
GU_HIGH_TOP = "https://www.gu-global.com/us/en/products/E360224-000/00"
GU_OXFORD = "https://www.gu-global.com/us/en/products/E360846-000/00?colorDisplayCode=09&sizeDisplayCode=075"

SHOE_GUIDES = {
    "GU": {"men": GU_HIGH_TOP, "women": GU_OXFORD},
    "MUJI": {"men": MUJI_US, "women": MUJI_US},
    "Gap": {"men": GAP_JP, "women": GAP_JP},
}

SHOE_MODELS = {
    GU_HIGH_TOP: "Unisex High Top Sneakers | UNDERCOVER",
    GU_OXFORD: "Women's Oxford Shoes",
}
