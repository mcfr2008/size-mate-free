"""Brand research and coverage slot metadata."""

from app.thai_sources import NANYANG_KHYA, WARRIX_CHEER

BRAND_RESEARCH = {
    "Warrix": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchWarrixDetail",
        "sources": [
            {"label_key": "researchWarrixSource", "label_th": "ตารางเสื้อเชียร์ 2024/25",
             "url": WARRIX_CHEER},
        ],
    },
    "Nanyang": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchNanyangDetail",
        "sources": [
            {"label_key": "researchNanyangSource", "label_th": "ตารางรองเท้าแตะ KHYA",
             "url": NANYANG_KHYA},
        ],
    },
    "Adidas": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchAdidasDetail",
        "sources": [
            {
                "label_key": "researchAdidasMenTopsSource",
                "label_th": "เสื้อผู้ชาย — US",
                "url": "https://www.adidas.com/us/help/size_charts/men-shirts_tops",
            },
            {
                "label_key": "researchAdidasWomenTopsSource",
                "label_th": "เสื้อผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-shirts_tops",
            },
            {
                "label_key": "researchAdidasMenPantsSource",
                "label_th": "กางเกงผู้ชาย — US",
                "url": "https://www.adidas.com/us/help/size_charts/men-pants_shorts",
            },
            {
                "label_key": "researchAdidasWomenPantsSource",
                "label_th": "กางเกงผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-pants_shorts",
            },
            {
                "label_key": "researchAdidasMenShoesSource",
                "label_th": "รองเท้าผู้ชาย — US",
                "url": "https://www.adidas.com/us/help/size_charts/men-shoes",
            },
            {
                "label_key": "researchAdidasWomenShoesSource",
                "label_th": "รองเท้าผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-shoes",
            },
            {
                "label_key": "researchAdidasWomenDressSource",
                "label_th": "เดรสและกระโปรงผู้หญิง — US",
                "url": "https://www.adidas.com/us/help/size_charts/women-dresses_skirts",
            },
            {
                "label_key": "researchAdidasHubSource",
                "label_th": "ศูนย์รวมตารางไซต์ — US",
                "url": "https://www.adidas.com/us/help/size_charts",
            },
        ],
    },
    "H&M": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchHmDetail",
        "sources": [
            {
                "label_key": "researchHmWomenSource",
                "label_th": "ตารางผู้หญิง — H&M อินโดนีเซีย",
                "url": "https://id.hm.com/en/pages/size-guide-women",
            },
            {
                "label_key": "researchHmMenSource",
                "label_th": "ตารางผู้ชาย — H&M UAE",
                "url": "https://ae.hm.com/en/fragments/pdp/size-guide/size-guide-men",
            },
            {
                "label_key": "researchHmUsSource",
                "label_th": "ศูนย์ตารางไซต์ — US",
                "url": "https://www2.hm.com/en_us/customer-service/sizeguide.html",
            },
        ],
    },
    "Puma": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchPumaDetail",
        "sources": [
            {
                "label_key": "researchPumaAuSource",
                "label_th": "ตารางสัดส่วนเสื้อผ้า — ออสเตรเลีย",
                "url": "https://au.puma.com/au/en/help/size-guide",
            },
            {
                "label_key": "researchPumaUsShoesSource",
                "label_th": "ตารางรองเท้า — US",
                "url": "https://us.puma.com/us/en/help/size-guide",
            },
            {
                "label_key": "researchPumaEuShoesSource",
                "label_th": "ตารางรองเท้า — EU",
                "url": "https://eu.puma.com/en/size-charts.html",
            },
        ],
    },
    "Nike": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchNikeDetail",
        "sources": [
            {
                "label_key": "researchNikeHubSource",
                "label_th": "ศูนย์รวมตารางไซต์ Nike",
                "url": "https://www.nike.com/size-fit",
            },
            {
                "label_key": "researchNikeWomenTopsSource",
                "label_th": "เสื้อผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-tops-alpha",
            },
            {
                "label_key": "researchNikeMenTopsSource",
                "label_th": "เสื้อผู้ชาย — US",
                "url": "https://www.nike.com/size-fit/mens-tops-alpha",
            },
            {
                "label_key": "researchNikeMenPantsSource",
                "label_th": "กางเกงผู้ชาย — US",
                "url": "https://www.nike.com/size-fit/mens-bottoms-alpha",
            },
            {
                "label_key": "researchNikeWomenPantsSource",
                "label_th": "กางเกงผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-bottoms-alpha",
            },
            {
                "label_key": "researchNikeWomenDressSource",
                "label_th": "เดรสผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-skirt-dress",
            },
            {
                "label_key": "researchNikeMenShoesSource",
                "label_th": "รองเท้าผู้ชาย — US",
                "url": "https://www.nike.com/size-fit/mens-footwear",
            },
            {
                "label_key": "researchNikeWomenShoesSource",
                "label_th": "รองเท้าผู้หญิง — US",
                "url": "https://www.nike.com/size-fit/womens-footwear",
            },
        ],
    },
    "New Balance": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchNewBalanceDetail",
        "sources": [
            {
                "label_key": "researchNewBalanceApparelSource",
                "label_th": "ตารางเสื้อผ้า — US (ไม่ระบุหน่วย)",
                "url": "https://www.newbalance.com/sizechart-apparel.html",
            },
            {
                "label_key": "researchNewBalanceShoesSource",
                "label_th": "ตารางรองเท้า — US",
                "url": "https://www.newbalance.com/size-guide.html",
            },
            {
                "label_key": "researchNewBalanceEsApparelSource",
                "label_th": "ตารางเสื้อผ้า — สเปน (เซนติเมตร)",
                "url": "https://www.newbalance.com/es/customercare-sizeguide-apparel.html",
            },
        ],
    },
    "ASICS": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchAsicsDetail",
        "sources": [
            {
                "label_key": "researchAsicsUsSource",
                "label_th": "ตารางไซซ์ — US (หน่วยนิ้ว)",
                "url": "https://www.asics.com/us/en-us/aligned-size-charts/",
            },
            {
                "label_key": "researchAsicsUkSource",
                "label_th": "คู่มือไซซ์ — UK (ไม่ระบุหน่วย)",
                "url": "https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/",
            },
            {
                "label_key": "researchAsicsNzSource",
                "label_th": "คู่มือไซซ์ — NZ (เซนติเมตร)",
                "url": "https://www.asics.com/nz/en-nz/size-guide",
            },
        ],
    },
    "Uniqlo": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchUniqloDetail",
        "sources": [
            {
                "label_key": "researchUniqloThFaqSource",
                "label_th": "วิธีดูตารางไซต์ — ไทย",
                "url": "https://faq-th.uniqlo.com/articles/en_US/Knowledge/How-to-check-compare-the-size-chart",
            },
            {
                "label_key": "researchUniqloUsFaqSource",
                "label_th": "วิธีเลือกไซต์ — US",
                "url": "https://faq-us.uniqlo.com/articles/en_US/FAQ/How-can-I-figure-out-my-size",
            },
            {
                "label_key": "researchUniqloMeasurementSource",
                "label_th": "ไกด์ความยาวตามส่วนสูง — ไทย",
                "url": "https://www.uniqlo.com/th/en/special-feature/measurement",
            },
            {
                "label_key": "researchUniqloThMenChartSource",
                "label_th": "ตารางไซต์ผู้ชาย — ไทย",
                "url": "https://www.uniqlo.com/th/en/size/sizechart.html?path=men",
            },
            {
                "label_key": "researchUniqloThWomenChartSource",
                "label_th": "ตารางไซต์ผู้หญิง — ไทย",
                "url": "https://www.uniqlo.com/th/en/size/sizechart.html?path=women",
            },
            {
                "label_key": "researchUniqloJpMenDimensionSource",
                "label_th": "ヌード寸法 (สัดส่วนร่างกาย) — ญี่ปุ่น",
                "url": "https://www.uniqlo.com/jp/ja/size/dimension_men.html",
            },
            {
                "label_key": "researchUniqloJpWomenDimensionSource",
                "label_th": "ヌード寸法 (สัดส่วนร่างกาย) — ญี่ปุ่น",
                "url": "https://www.uniqlo.com/jp/ja/size/dimension_women.html",
            },
            {
                "label_key": "researchUniqloJpShoeSizeSource",
                "label_th": "ตารางรองเท้า (対応サイズ cm) — ญี่ปุ่น",
                "url": "https://www.uniqlo.com/jp/ja/size/451108_size.html",
            },
        ],
    },
    "Zara": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchZaraDetail",
        "sources": [
            {
                "label_key": "researchZaraDressGarmentSource",
                "label_th": "นำเข้าแล้ว: เดรส (flat garment cm)",
                "url": "https://www.zara.com/th/en/long-satin-dress-p07871061.html",
            },
            {
                "label_key": "researchZaraTopsGarmentSource",
                "label_th": "นำเข้าแล้ว: เสื้อผู้หญิง (flat garment cm)",
                "url": "https://www.zara.com/th/en/fitted-cotton-t-shirt-p06145101.html",
            },
            {
                "label_key": "researchZaraPantsGarmentSource",
                "label_th": "นำเข้าแล้ว: กางเกงผู้หญิง (flat garment cm)",
                "url": "https://www.zara.com/th/en/cotton-pleated-trousers-p06145100.html",
            },
            {
                "label_key": "researchZaraMenTopsGarmentSource",
                "label_th": "นำเข้าแล้ว: เสื้อผู้ชาย (flat garment cm)",
                "url": "https://www.zara.com/th/en/basic-medium-weight-t-shirt--02-p01887411.html",
            },
            {
                "label_key": "researchZaraMenPantsGarmentSource",
                "label_th": "นำเข้าแล้ว: กางเกงผู้ชาย (flat garment cm)",
                "url": "https://www.zara.com/th/en/relaxed-fit-pleated-trousers-p05070805.html",
            },
            {
                "label_key": "researchZaraWomenShoesGarmentSource",
                "label_th": "นำเข้าแล้ว: รองเท้าผู้หญิง (usable length cm)",
                "url": "https://www.zara.com/th/en/bow-heeled-shoes-p13237810.html",
            },
            {
                "label_key": "researchZaraMenShoesGarmentSource",
                "label_th": "นำเข้าแล้ว: รองเท้าผู้ชาย (usable length cm)",
                "url": "https://www.zara.com/th/en/leather-shoes-p12481820.html",
            },
            {
                "label_key": "researchZaraThSource",
                "label_th": "What's My Size — ไทย",
                "url": "https://www.zara.com/th/en/help-center/MySize",
            },
            {
                "label_key": "researchZaraMySizeSource",
                "label_th": "What's My Size — ทางการ",
                "url": "https://www.zara.com/ww/en/help-center/MySize",
            },
        ],
    },
    "COS": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchCosDetail",
        "sources": [
            {
                "label_key": "researchCosJpApparelSource",
                "label_th": "ตารางไซต์เสื้อผ้า (cm) — ญี่ปุ่น",
                "url": "https://www.cos.com/ja-jp/customer-service/size-guide",
            },
            {
                "label_key": "researchCosThShoesSource",
                "label_th": "ตารางรองเท้าผู้หญิง (cm) — ไทย",
                "url": "https://th.cos.com/th_en/size-guide-see",
            },
            {
                "label_key": "researchCosAeMenShoesSource",
                "label_th": "ตารางรองเท้าผู้ชาย (cm) — UAE",
                "url": "https://ae.cos.com/en/fragments/pdp/size-guide/size-guide-men",
            },
            {
                "label_key": "researchCosUsSource",
                "label_th": "ตารางไซต์ — US",
                "url": "https://www.cos.com/en-us/customer-service/size-guide",
            },
        ],
    },
    "MUJI": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchMujiDetail",
        "sources": [
            {
                "label_key": "researchMujiMenSource",
                "label_th": "ตารางตัวผู้ชาย — FAQ ญี่ปุ่น",
                "url": "https://faq.muji.com/%E7%B4%B3%E5%A3%AB%E3%82%A6%E3%82%A7%E3%82%A2%E3%83%BB%E3%82%A4%E3%83%B3%E3%83%8A%E3%83%BC%E3%83%BB%E3%83%9B%E3%83%BC%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efb5484441d000233543ab",
            },
            {
                "label_key": "researchMujiWomenSource",
                "label_th": "ตารางตัวผู้หญิง — FAQ ญี่ปุ่น",
                "url": "https://faq.muji.com/%E5%A9%A6%E4%BA%BA%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA-65efa1696084160025ad6786",
            },
        ],
    },
    "GU": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchGuDetail",
        "sources": [
            {
                "label_key": "researchGuMenSource",
                "label_th": "ตารางตัวผู้ชาย — ญี่ปุ่น",
                "url": "https://www.gu-global.com/jp/ja/size/dimension_men.html",
            },
            {
                "label_key": "researchGuWomenSource",
                "label_th": "ตารางตัวผู้หญิง — ญี่ปุ่น",
                "url": "https://www.gu-global.com/jp/ja/size/dimension_women.html",
            },
            {
                "label_key": "researchGuPantsSource",
                "label_th": "กางเกงผู้ชาย ปรับช่วงเอวปี 2026",
                "url": "https://faq.gu-global.com/articles/Knowledge/100001846/",
            },
        ],
    },
    "Decathlon": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchDecathlonDetail",
        "sources": [
            {
                "label_key": "researchDecathlonSource",
                "label_th": "ตารางไซส์ — US (เสื้อผ้าเป็นนิ้ว รองเท้ามีซม.)",
                "url": "https://www.decathlon.com/pages/size-guides",
            },
        ],
    },
    "Lacoste": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchLacosteDetail",
        "sources": [
            {
                "label_key": "researchLacosteSource",
                "label_th": "ตารางไซส์ — US (มีแถวเซนติเมตร)",
                "url": "https://www.lacoste.com/us/sizeguide",
            },
        ],
    },
    "Gap": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchGapDetail",
        "sources": [
            {
                "label_key": "researchGapUkSource",
                "label_th": "ตารางไซส์ — UK (มีคอลัมน์ซม.)",
                "url": "https://www.gap.co.uk/size-guide",
            },
        ],
    },
    "Levi's": {
        "status": "partial",
        "status_key": "researchPartialStatus",
        "detail_key": "researchLevisDetail",
        "sources": [
            {
                "label_key": "researchLevisUsSource",
                "label_th": "ตารางไซต์เสื้อผ้าและกางเกง — US",
                "url": "https://www.levi.com/US/en_US/info/sizeguide",
            },
            {
                "label_key": "researchLevisHelpSource",
                "label_th": "คู่มือไซต์สินค้า — Levi's Help",
                "url": "https://help.levi.com/hc/en-us/articles/360025097092-Levi-s-Product-Size-Guide",
            },
        ],
    },
}

DEFAULT_BRAND_RESEARCH = {
    "status": "pending",
    "status_key": "researchPendingStatus",
    "detail_key": "researchPendingDetail",
    "sources": [],
}

COVERAGE_SLOTS = (
    ("tops", "men", "coverageTopsMen"),
    ("tops", "women", "coverageTopsWomen"),
    ("pants", "men", "coveragePantsMen"),
    ("pants", "women", "coveragePantsWomen"),
    ("dress", "women", "coverageDressWomen"),
    ("shoes", "men", "coverageShoesMen"),
    ("shoes", "women", "coverageShoesWomen"),
)
SLOT_ORDER = {slot[:2]: index for index, slot in enumerate(COVERAGE_SLOTS)}
COVERAGE_SLOT_TOTAL = len(COVERAGE_SLOTS)
