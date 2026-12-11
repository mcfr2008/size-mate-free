const translations = {
  th: {
    documentTitle: "SizeMate — เลือกไซต์เสื้อผ้าและรองเท้า",
    skipToForm: "ข้ามไปกรอกสัดส่วน",
    pageTitle: "เลือกไซต์ให้พอดีกับคุณ",
    pageSubtitle: "กรอกสัดส่วนของคุณ เพื่อดูไซต์แนะนำจากตารางของแต่ละแบรนด์",
    productTypes: "เสื้อผ้าและรองเท้า",
    categoryTabsLabel: "เลือกประเภทสินค้า",
    clothingTab: "เสื้อผ้า",
    shoesTab: "รองเท้า",
    convertTab: "แปลงไซต์รองเท้า",
    clothingCategoryLabel: "ประเภทเสื้อผ้า",
    tops: "เสื้อท่อนบน",
    pants: "กางเกง",
    dress: "เดรส",
    wearerGroupLabel: "กลุ่มผู้สวมใส่",
    men: "ผู้ชาย",
    women: "ผู้หญิง",
    unisex: "ไม่จำกัดเพศ",
    kids: "เด็ก",
    unitLabel: "หน่วยวัด",
    centimeters: "เซนติเมตร (cm)",
    inches: "นิ้ว (in)",
    millimeters: "มิลลิเมตร (mm)",
    brandLabel: "แบรนด์",
    bodyMeasurements: "สัดส่วนของคุณ",
    optionalMeasurements: "ไม่จำเป็นต้องกรอกทุกช่อง ระบบจะใช้เฉพาะข้อมูลที่กรอก",
    howToMeasure: "วิธีวัด",
    measureGuide: "วัดรอบอก รอบเอว และรอบสะโพก โดยให้สายวัดแนบลำตัวแต่ไม่รัดแน่น",
    heightLabel: "ส่วนสูง",
    chestLabel: "รอบอก",
    waistLabel: "รอบเอว",
    hipLabel: "รอบสะโพก",
    footMeasurements: "ขนาดเท้า",
    footMeasureGuide: "ยืนบนพื้นราบ แล้ววัดจากส้นเท้าถึงปลายนิ้วที่ยาวที่สุด",
    footLengthLabel: "ความยาวเท้า",
    fitPreferenceLabel: "ความพอดีที่ต้องการ",
    regularFit: "พอดี",
    slimFit: "กระชับ",
    looseFit: "หลวมสบาย",
    measurementPrivacy: "ข้อมูลที่กรอกใช้คำนวณคำแนะนำไซต์",
    recommendButton: "ดูไซต์ที่แนะนำ",
    resultHeading: "ไซต์ที่แนะนำ",
    resultEmpty: "กรอกสัดส่วน แล้วกดดูไซต์ที่แนะนำ ผลจะอยู่บนใบนี้",
    resultPending: "กำลังเทียบกับตารางไซต์",
    beforeBuying: "ก่อนเลือกซื้อ",
    sizeNote: "ไซต์อาจต่างกันตามแบรนด์และประเทศ ควรตรวจตารางไซต์ของสินค้าก่อนสั่งซื้อ",
    sourcesByBrand: "แหล่งอ้างอิงข้อมูล",
    sourcesIntro: "แหล่งข้อมูลแยกตามแบรนด์ หมวดสินค้า และภูมิภาค",
    researchOverviewTitle: "ความคืบหน้าการตรวจสอบ",
    researchOverviewBody: "ยังไม่มีแบรนด์ใดยืนยันข้อมูลครบทุกหมวดที่ SizeMate รองรับ ข้อมูลในระบบยังเป็นตัวอย่างและไม่ใช้แนะนำไซต์",
    researchPartialCount: "พบข้อมูลบางหมวด",
    researchCheckedCount: "ตรวจแล้ว แต่ยังยืนยันตารางไม่ได้",
    researchPendingCount: "ยังไม่มีผลยืนยัน",
    researchPartialStatus: "พบข้อมูลบางหมวด",
    researchCheckedStatus: "ตรวจแล้ว · ยังยืนยันไม่ได้",
    researchPendingStatus: "ยังไม่มีผลยืนยัน",
    researchEvidenceTitle: "ผลการค้นคว้า",
    researchNikeDetail: "ยืนยันได้เฉพาะตารางเสื้อผู้หญิง US และ UK; หมวดอื่นยังไม่ยืนยันในรอบนี้",
    researchNewBalanceDetail: "พบตารางรองเท้า Men’s/Unisex ที่ระบุความยาวเท้าเป็น cm; ตารางเสื้อผ้าไม่ระบุหน่วย จึงยังไม่นำมาใช้; ไม่พบตารางเดรสเฉพาะ",
    researchAsicsDetail: "พบตารางกางเกง US ที่ระบุหน่วยนิ้ว และตารางเสื้อผ้า UK ที่ไม่ระบุหน่วย; ไม่พบตารางเดรสหรือรองเท้า Unisex",
    researchCheckedDetail: "ตรวจหน้าเว็บทางการแล้ว แต่ยังเข้าถึงหรือยืนยันตารางขนาดที่ตรงหมวดไม่ได้ จึงยังไม่นับเป็นข้อมูลยืนยัน",
    researchPendingDetail: "ยังไม่มีบันทึกที่ยืนยันตารางจากแหล่งทางการสำหรับแบรนด์นี้",
    researchDataNotImported: "ผลค้นคว้ายังไม่ถูกนำเข้าเป็นข้อมูลสำหรับการแนะนำไซต์ ตารางที่มีในระบบยังเป็นข้อมูลตัวอย่าง",
    researchNikeUsSource: "ตารางเสื้อผู้หญิง — US",
    researchNikeUkSource: "ตารางเสื้อผู้หญิง — UK",
    researchNewBalanceApparelSource: "ตารางเสื้อผ้า — US (ไม่ระบุหน่วย)",
    researchNewBalanceShoesSource: "ตารางรองเท้า — US",
    researchAsicsUsSource: "ตารางไซซ์ — US (หน่วยนิ้ว)",
    researchAsicsUkSource: "คู่มือไซซ์ — UK (ไม่ระบุหน่วย)",
    appDataStatusLabel: "สถานะข้อมูลในระบบ",
    appChartVerified: "มีตารางที่ยืนยันแล้ว",
    appChartSample: "ข้อมูลตัวอย่าง · ไม่ใช้แนะนำไซต์",
    appChartMissing: "ยังไม่มีตารางที่ยืนยัน",
    partialSampleNote: "หมวดอื่นยังเป็นข้อมูลตัวอย่าง และไม่ได้อ้างอิงจากลิงก์ด้านบน",
    viewSourceChart: "ดูตารางต้นทาง",
    sourceLinkDisclaimer: "ลิงก์ตารางที่ใช้แนะนำไซต์จะแสดงเมื่อยืนยันชาร์ตแล้ว ส่วนลิงก์ในผลค้นคว้าเป็นแหล่งที่ตรวจดู",
    footerText: "SizeMate · ช่วยให้เลือกไซต์ได้มั่นใจขึ้น",
    brandLogoDisclaimer: "โลโก้และเครื่องหมายการค้าเป็นของเจ้าของแต่ละแบรนด์ ใช้เพื่อระบุตัวตนเท่านั้น ไม่ได้เป็นการรับรอง",
    converterHeading: "แปลงไซต์รองเท้า",
    converterIntro: "กรอกความยาวเท้าเป็นเซนติเมตร เพื่อดูไซต์เทียบในแต่ละภูมิภาค",
    converterInput: "ความยาวเท้า (cm)",
    convertButton: "แปลงไซต์",
    convertedHeading: "ไซต์รองเท้าเทียบเท่า",
    conversionDisclaimer: "การเทียบนี้เป็นค่าประมาณ ไซต์จริงอาจต่างกันตามแบรนด์",
    closestScore: "คะแนนความใกล้เคียง",
    equivalentSizes: "ไซต์เทียบเคียง",
    sourceOfficial: "เว็บไซต์ทางการ",
    sourceMarketplace: "ร้านค้าออนไลน์",
    sourceUser: "ข้อมูลจากผู้ใช้",
    sourceSample: "ข้อมูลตัวอย่าง",
    sourceUnknown: "ไม่ระบุ",
    sourceHeading: "ที่มาของตารางไซต์",
    regionLabel: "ประเทศ/ภูมิภาค",
    effectiveDate: "มีผลตั้งแต่",
    openSource: "เปิดแหล่งข้อมูล",
    sampleWarning: "ข้อมูลนี้เป็นตัวอย่างสำหรับทดลองใช้ ไม่ใช่ตารางไซต์ที่แบรนด์รับรอง",
    noGoodFit: "ไม่พบไซต์ที่พอดี",
    betweenSizes: (first, second) => `อยู่ระหว่างไซต์ ${first} และ ${second}`,
    errorHeading: "ไม่สามารถแนะนำไซต์ได้",
    errorBrandNotFound: "ไม่พบแบรนด์ที่เลือก",
    errorChartNotFound: "ไม่พบตารางไซต์ที่ตรวจสอบแล้วสำหรับแบรนด์และหมวดสินค้านี้",
    errorFootLength: "ความยาวเท้าต้องอยู่ระหว่าง 10–40 เซนติเมตร",
    errorHeight: "ส่วนสูงต้องอยู่ระหว่าง 50–250 เซนติเมตร",
    errorNumeric: "กรุณากรอกตัวเลขสำหรับไซต์",
    sizeUnavailable: "ไม่ระบุ",
    usMen: "US (ผู้ชาย)",
    usWomen: "US (ผู้หญิง)",
    jpCm: "JP (ซม.)",
    mondopoint: "มอนโดพอยต์ (มม.)",
  },
  en: {
    documentTitle: "SizeMate — Clothing and Shoe Size Finder",
    skipToForm: "Skip to measurements",
    pageTitle: "Find the right fit for you",
    pageSubtitle: "Enter your measurements to see size recommendations from each brand's chart.",
    productTypes: "Clothing and shoes",
    categoryTabsLabel: "Choose a product category",
    clothingTab: "Clothing",
    shoesTab: "Shoes",
    convertTab: "Convert shoe sizes",
    clothingCategoryLabel: "Clothing type",
    tops: "Tops",
    pants: "Pants",
    dress: "Dresses",
    wearerGroupLabel: "Size group",
    men: "Men",
    women: "Women",
    unisex: "Unisex",
    kids: "Kids",
    unitLabel: "Measurement unit",
    centimeters: "Centimeters (cm)",
    inches: "Inches (in)",
    millimeters: "Millimeters (mm)",
    brandLabel: "Brand",
    bodyMeasurements: "Your measurements",
    optionalMeasurements: "You don't need to fill in every field. Only entered values are used.",
    howToMeasure: "How to measure",
    measureGuide: "Measure your chest, waist, and hips with the tape level and snug, but not tight.",
    heightLabel: "Height",
    chestLabel: "Chest",
    waistLabel: "Waist",
    hipLabel: "Hips",
    footMeasurements: "Foot measurements",
    footMeasureGuide: "Stand on a flat surface and measure from your heel to your longest toe.",
    footLengthLabel: "Foot length",
    fitPreferenceLabel: "Preferred fit",
    regularFit: "Regular",
    slimFit: "Snug",
    looseFit: "Relaxed",
    measurementPrivacy: "Your measurements are used to calculate size recommendations.",
    recommendButton: "Get size recommendations",
    resultHeading: "Recommended size",
    resultEmpty: "Enter your measurements, then ask for a size. The result stays on this slip.",
    resultPending: "Comparing your measurements with the size chart",
    beforeBuying: "Before you buy",
    sizeNote: "Sizing varies by brand and country. Check the item's size chart before ordering.",
    sourcesByBrand: "Data sources",
    sourcesIntro: "Sources are listed by brand, product category, and region.",
    researchOverviewTitle: "Research progress",
    researchOverviewBody: "No brand has verified charts for every category supported by SizeMate. The app still contains sample data, which is not used for recommendations.",
    researchPartialCount: "Partial findings",
    researchCheckedCount: "Checked; charts not verified",
    researchPendingCount: "No verified findings yet",
    researchPartialStatus: "Partial findings",
    researchCheckedStatus: "Checked; not verified",
    researchPendingStatus: "No verified findings",
    researchEvidenceTitle: "Research findings",
    researchNikeDetail: "Only the US and UK women's tops charts were verified; other categories remain unverified in this review.",
    researchNewBalanceDetail: "A men's/unisex footwear guide specifies foot length in cm. The apparel chart does not state its units, so it is not used; no dedicated dress chart was verified.",
    researchAsicsDetail: "The US bottoms chart specifies inches. The UK apparel chart does not state its units; no dedicated dress or unisex footwear chart was verified.",
    researchCheckedDetail: "Official pages were checked, but a size chart for the relevant categories could not be accessed or verified, so these are not counted as verified findings.",
    researchPendingDetail: "There is no recorded finding that verifies a size chart from an official source for this brand.",
    researchDataNotImported: "These findings have not been imported into size recommendations. The charts currently in the app remain sample data.",
    researchNikeUsSource: "Women's tops chart — US",
    researchNikeUkSource: "Women's tops chart — UK",
    researchNewBalanceApparelSource: "Apparel chart — US (units unspecified)",
    researchNewBalanceShoesSource: "Footwear guide — US",
    researchAsicsUsSource: "Size charts — US (inches)",
    researchAsicsUkSource: "Size guide — UK (units unspecified)",
    appDataStatusLabel: "Data currently in the app",
    appChartVerified: "Verified chart available",
    appChartSample: "Sample data · not used for recommendations",
    appChartMissing: "No verified chart yet",
    partialSampleNote: "Other categories still use sample data and are not based on the links above.",
    viewSourceChart: "View source chart",
    sourceLinkDisclaimer: "Recommendation chart links appear only after verification; research links show pages that were reviewed.",
    footerText: "SizeMate · Find a fit that feels right",
    brandLogoDisclaimer: "Brand logos and trademarks belong to their owners and are shown for identification only; no endorsement is implied.",
    converterHeading: "Convert shoe sizes",
    converterIntro: "Enter your foot length in centimeters to compare sizes across regions.",
    converterInput: "Foot length (cm)",
    convertButton: "Convert sizes",
    convertedHeading: "Equivalent shoe sizes",
    conversionDisclaimer: "Conversions are approximate. Actual sizing may vary by brand.",
    closestScore: "Measurement match score",
    equivalentSizes: "Equivalent sizes",
    sourceOfficial: "Official website",
    sourceMarketplace: "Online marketplace",
    sourceUser: "User-submitted data",
    sourceSample: "Sample data",
    sourceUnknown: "Unspecified",
    sourceHeading: "Size chart source",
    regionLabel: "Region",
    effectiveDate: "Effective from",
    openSource: "Open source",
    sampleWarning: "This is sample data for trying the app, not a brand-verified size chart.",
    noGoodFit: "No close size match was found.",
    betweenSizes: (first, second) => `Between sizes ${first} and ${second}.`,
    errorHeading: "Could not recommend a size",
    errorBrandNotFound: "The selected brand was not found.",
    errorChartNotFound: "No verified size chart was found for this brand and category.",
    errorFootLength: "Foot length must be between 10 and 40 centimeters.",
    errorHeight: "Height must be between 50 and 250 centimeters.",
    errorNumeric: "Enter a number for the size.",
    sizeUnavailable: "Unavailable",
    usMen: "US (Men)",
    usWomen: "US (Women)",
    jpCm: "JP (cm)",
    mondopoint: "Mondopoint (mm)",
  },
};

const tabs = document.querySelectorAll("[data-category]");
const categoryInput = document.querySelector("#category");
const bodyFields = document.querySelector("#body-fields");
const shoeFields = document.querySelector("#shoe-fields");
const fitField = document.querySelector("#fit-field");
const clothingCategoryField = document.querySelector("#clothing-category-field");
const unit = document.querySelector("#unit");
const brandSelect = document.querySelector("#brand");
const selectedBrandLogo = document.querySelector("#selected-brand-logo");
const selectedBrandInitial = document.querySelector("#selected-brand-initial");
const resultCard = document.querySelector("#result");
const formCard = document.querySelector("#form-card");
const resultTitle = document.querySelector("#result-title");
let selectedUnit = unit.value;
let language = localStorage.getItem("sizemate-language") === "en" ? "en" : "th";
let converterMode = false;
let lastRecommendation = null;
let lastConversion = null;
let converterFootLength = "25";

const unitLabels = {cm: "cm", inch: "in", mm: "mm"};

function t(key, ...args) {
  const value = translations[language][key] ?? translations.en[key] ?? key;
  return typeof value === "function" ? value(...args) : value;
}

function convertMeasurement(value, fromUnit, toUnit) {
  const cm = fromUnit === "inch" ? value * 2.54 : fromUnit === "mm" ? value / 10 : value;
  const converted = toUnit === "inch" ? cm / 2.54 : toUnit === "mm" ? cm * 10 : cm;
  return Number(converted.toFixed(toUnit === "mm" ? 0 : 1));
}

function applyLanguage() {
  document.documentElement.lang = language;
  document.title = t("documentTitle");
  document.querySelectorAll("[data-i18n]").forEach(element => {
    element.textContent = t(element.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-aria]").forEach(element => {
    element.setAttribute("aria-label", t(element.dataset.i18nAria));
  });
  document.querySelectorAll("[data-language]").forEach(button => {
    const active = button.dataset.language === language;
    button.setAttribute("aria-pressed", String(active));
  });

  if (!resultCard.classList.contains("hidden")) {
    if (converterMode) {
      if (lastConversion) renderConversion(lastConversion);
      else showConverter();
    } else if (lastRecommendation) {
      renderResult(lastRecommendation, false);
    } else {
      showEmptyResult();
    }
  }
}

document.querySelectorAll("[data-language]").forEach(button => {
  button.addEventListener("click", () => {
    language = button.dataset.language;
    localStorage.setItem("sizemate-language", language);
    applyLanguage();
  });
});

function bindBrandLogoFallbacks(root = document) {
  root.querySelectorAll(".brand-logo-image").forEach(image => {
    if (image.dataset.fallbackBound) return;
    image.dataset.fallbackBound = "true";
    const fallback = image.nextElementSibling;
    image.addEventListener("error", () => {
      image.hidden = true;
      if (fallback) fallback.hidden = false;
    });
    image.addEventListener("load", () => {
      image.hidden = false;
      if (fallback) fallback.hidden = true;
    });
    if (image.complete) {
      if (image.naturalWidth === 0) image.dispatchEvent(new Event("error"));
      else image.dispatchEvent(new Event("load"));
    }
  });
}

function updateSelectedBrandLogo() {
  const option = brandSelect.selectedOptions[0];
  if (!option) return;
  selectedBrandInitial.textContent = option.dataset.brandInitial || "?";
  const logoUrl = option.dataset.logoUrl;
  if (logoUrl) {
    selectedBrandLogo.hidden = false;
    selectedBrandLogo.src = logoUrl;
  } else {
    selectedBrandLogo.removeAttribute("src");
    selectedBrandLogo.hidden = true;
    selectedBrandInitial.hidden = false;
  }
}

brandSelect.addEventListener("change", updateSelectedBrandLogo);

function setCategory(category) {
  tabs.forEach(tab => {
    const active = tab.dataset.category === category;
    tab.classList.toggle("active", active);
    tab.setAttribute("aria-selected", String(active));
  });
  const isShoes = category === "shoes";
  const isConvert = category === "convert";
  converterMode = isConvert;
  categoryInput.value = isShoes ? "shoes" : document.querySelector("#clothing-category").value;
  bodyFields.hidden = isShoes || isConvert;
  shoeFields.hidden = !isShoes;
  fitField.hidden = isShoes || isConvert;
  clothingCategoryField.hidden = isShoes || isConvert;
  formCard.hidden = isConvert;
  resultCard.classList.remove("hidden");
  if (isConvert) {
    lastConversion = null;
    showConverter();
  } else if (lastRecommendation) {
    renderResult(lastRecommendation, false);
  } else {
    showEmptyResult();
  }
}

tabs.forEach(tab => tab.addEventListener("click", () => setCategory(tab.dataset.category)));
document.querySelector("#clothing-category").addEventListener("change", event => {
  if (categoryInput.value !== "shoes") categoryInput.value = event.target.value;
});

unit.addEventListener("change", () => {
  const newUnit = unit.value;
  document.querySelectorAll("input[data-measure]").forEach(input => {
    if (input.value !== "") {
      input.value = convertMeasurement(Number(input.value), selectedUnit, newUnit);
    }
    if (input.dataset.minCm) {
      input.min = convertMeasurement(Number(input.dataset.minCm), "cm", newUnit);
      input.max = convertMeasurement(Number(input.dataset.maxCm), "cm", newUnit);
    }
    input.step = newUnit === "mm" ? "1" : "0.1";
  });
  document.querySelectorAll(".unit-label").forEach(label => {
    label.textContent = `(${unitLabels[newUnit]})`;
  });
  selectedUnit = newUnit;
});

document.querySelector("#recommend-form").addEventListener("submit", async event => {
  event.preventDefault();
  const form = event.currentTarget;
  const submit = form.querySelector("[type=submit]");
  const data = new FormData(form);
  const measurements = {};
  for (const [key, value] of data.entries()) {
    if (["height", "chest", "waist", "hip", "foot_length"].includes(key) && value !== "") {
      measurements[key] = Number(value);
    }
  }
  const payload = {
    gender: data.get("gender"),
    unit: data.get("unit"),
    measurements,
    brand_id: Number(data.get("brand_id")),
    category: data.get("category") === "shoes" ? "shoes" : data.get("category-choice"),
    fit_preference: data.get("fit_preference"),
  };
  submit.disabled = true;
  submit.setAttribute("aria-busy", "true");
  resultCard.classList.remove("hidden");
  document.querySelector("#result-content").innerHTML = `<p class="ticket-pending">${escapeHtml(t("resultPending"))}</p>`;
  try {
    const response = await fetch("/api/v1/recommend", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload),
    });
    const result = await response.json();
    converterMode = false;
    lastRecommendation = response.ok ? result : {error: result.detail};
    renderResult(lastRecommendation);
  } finally {
    submit.disabled = false;
    submit.removeAttribute("aria-busy");
  }
});

function showEmptyResult() {
  resultTitle.textContent = t("resultHeading");
  resultCard.classList.remove("hidden");
  document.querySelector("#result-content").innerHTML = `<p class="ticket-empty">${escapeHtml(t("resultEmpty"))}</p>`;
}

function localizedError(error) {
  const errorKeys = {
    "Brand not found": "errorBrandNotFound",
    "Verified chart not found": "errorChartNotFound",
    "Foot length must be between 10 and 40 cm": "errorFootLength",
    "Height must be between 50 and 250 cm": "errorHeight",
    "Size must be numeric": "errorNumeric",
  };
  return errorKeys[error] ? t(errorKeys[error]) : error;
}

function localizedNote(note) {
  if (language === "en") {
    if (note.startsWith("ไม่มีไซต์ที่พอดี")) return t("noGoodFit");
    const between = note.match(/^อยู่ระหว่าง (.+) และ (.+)$/);
    if (between) return t("betweenSizes", between[1], between[2]);
  }
  return note;
}

function renderResult(result, shouldScroll = true) {
  const content = document.querySelector("#result-content");
  resultTitle.textContent = t("resultHeading");
  resultCard.classList.remove("hidden");
  if (result.error) {
    content.innerHTML = `<div class="alert alert-danger mb-0"><h2 class="h3">${escapeHtml(t("errorHeading"))}</h2><p class="mb-0">${escapeHtml(localizedError(result.error))}</p></div>`;
    return;
  }
  const best = result.recommendations[0];
  const bestSize = !best || best.size === "Unknown" ? t("sizeUnavailable") : best.size;
  const bestConfidence = best?.confidence ?? 0;
  const rows = result.recommendations.slice(1).map(item => {
    const size = item.size === "Unknown" ? t("sizeUnavailable") : item.size;
    return `<div class="size-row"><strong>${escapeHtml(size)}</strong><span class="confidence">${item.confidence}%</span></div>`;
  }).join("");
  const conversionLabels = {
    "US Men": t("usMen"),
    "US Women": t("usWomen"),
    "JP/CM": t("jpCm"),
    Mondopoint: t("mondopoint"),
  };
  const conversions = Object.entries(result.conversions || {}).map(([key, value]) =>
    `<div><small>${escapeHtml(conversionLabels[key] || key)}</small><br><strong>${escapeHtml(value)}</strong></div>`
  ).join("");
  const sourceUrl = result.chart_source.url || "";
  const isSample = sourceUrl.includes("example.com");
  const sourceTypes = {
    official: t("sourceOfficial"),
    marketplace: t("sourceMarketplace"),
    user_submitted: t("sourceUser"),
  };
  const sourceType = isSample ? t("sourceSample") : (sourceTypes[result.chart_source.type] || t("sourceUnknown"));
  const effectiveDate = new Date(`${result.chart_source.updated}T00:00:00`);
  const updatedDate = Number.isNaN(effectiveDate.valueOf())
    ? result.chart_source.updated
    : effectiveDate.toLocaleDateString(language === "th" ? "th-TH" : "en-US", {day: "numeric", month: "short", year: "numeric"});
  const note = result.note ? localizedNote(result.note) : "";
  const brandInitial = escapeHtml(String(result.brand).trim().charAt(0).toUpperCase());
  const brandLogo = result.brand_logo_url
    ? `<span class="brand-logo-frame result-brand-logo" aria-hidden="true"><img class="brand-logo-image" src="${escapeHtml(result.brand_logo_url)}" alt=""><span class="brand-logo-fallback" hidden>${brandInitial}</span></span>`
    : `<span class="brand-logo-frame result-brand-logo" aria-hidden="true"><span class="brand-logo-fallback">${brandInitial}</span></span>`;

  content.innerHTML = `
    <div class="result-brand-heading">${brandLogo}<p class="result-brand-name">${escapeHtml(result.brand)}</p></div>
    ${note ? `<div class="note">${escapeHtml(note)}</div>` : ""}
    ${isSample ? `<div class="alert alert-warning">${escapeHtml(t("sampleWarning"))}</div>` : ""}
    <p class="size-hero"><span class="size-hero-value">${escapeHtml(bestSize)}</span></p>
    <p class="size-hero-meta"><span>${escapeHtml(t("closestScore"))}</span><strong class="confidence">${bestConfidence}%</strong></p>
    ${rows ? `<div class="size-list">${rows}</div>` : ""}
    ${conversions ? `<h3 class="block-title">${escapeHtml(t("equivalentSizes"))}</h3><div class="conversion">${conversions}</div>` : ""}
    <p class="source">${escapeHtml(t("sourceHeading"))}: ${escapeHtml(sourceType)} · ${escapeHtml(t("regionLabel"))} ${escapeHtml(result.chart_source.region)}<br>
      ${escapeHtml(t("effectiveDate"))} ${escapeHtml(updatedDate)}
      ${sourceUrl && !isSample ? `<br><a href="${escapeHtml(sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(t("openSource"))}</a>` : ""}</p>
  `;
  bindBrandLogoFallbacks(content);
  if (shouldScroll) resultCard.scrollIntoView({behavior: "smooth", block: "nearest"});
}

function showConverter() {
  converterMode = true;
  resultTitle.textContent = t("converterHeading");
  resultCard.classList.remove("hidden");
  document.querySelector("#result-content").innerHTML = `
    <p class="converter-intro">${escapeHtml(t("converterIntro"))}</p>
    <label class="form-label" for="convert-foot">${escapeHtml(t("converterInput"))}</label>
    <input class="form-control mb-3" id="convert-foot" type="number" min="10" max="40" step="0.1" value="${escapeHtml(converterFootLength)}">
    <button class="btn btn-primary" id="convert-button" type="button"><i class="ti ti-arrows-exchange icon me-1"></i>${escapeHtml(t("convertButton"))}</button>
  `;
  document.querySelector("#convert-foot").addEventListener("input", event => {
    converterFootLength = event.currentTarget.value;
  });
  document.querySelector("#convert-button").addEventListener("click", async () => {
    const cm = converterFootLength;
    const response = await fetch(`/api/v1/convert?category=shoes&from=JP&size=${encodeURIComponent(cm)}`);
    const result = await response.json();
    if (!response.ok) {
      document.querySelector("#result-content").innerHTML =
        `<div class="alert alert-danger mb-0">${escapeHtml(localizedError(result.detail))}</div>`;
      return;
    }
    lastConversion = result;
    renderConversion(result);
  });
}

function renderConversion(result) {
  const conversionLabels = {
    "US Men": t("usMen"),
    "US Women": t("usWomen"),
    "JP/CM": t("jpCm"),
    Mondopoint: t("mondopoint"),
  };
  resultTitle.textContent = t("converterHeading");
  document.querySelector("#result-content").innerHTML = `
    <p class="block-title">${escapeHtml(t("convertedHeading"))}</p>
    <div class="conversion">${Object.entries(result).map(([key, value]) =>
      `<div><small>${escapeHtml(conversionLabels[key] || key)}</small><br><strong>${escapeHtml(value)}</strong></div>`
    ).join("")}</div>
    <p class="source">${escapeHtml(t("conversionDisclaimer"))}</p>
  `;
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, character => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  })[character]);
}

bindBrandLogoFallbacks();
updateSelectedBrandLogo();
applyLanguage();
