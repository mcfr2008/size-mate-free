const translations = {
  th: {
    documentTitle: "SizeMate — เลือกไซต์เสื้อผ้าและรองเท้า",
    skipToForm: "ข้ามไปกรอกสัดส่วน",
    pagePretitle: "คู่มือแนะนำไซต์",
    pageTitle: "เลือกไซต์ให้พอดีกับคุณ",
    pageSubtitle: "กรอกสัดส่วนของคุณ เพื่อดูไซต์แนะนำจากตารางของแต่ละแบรนด์",
    productTypes: "เสื้อผ้าและรองเท้า",
    categoryTabsLabel: "เลือกประเภทสินค้า",
    clothingTab: "เสื้อผ้า",
    shoes: "รองเท้า",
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
    unitLabel: "หน่วยวัด",
    centimeters: "เซนติเมตร (cm)",
    inches: "นิ้ว (in)",
    millimeters: "มิลลิเมตร (mm)",
    brandLabel: "แบรนด์ที่อยากซื้อ",
    modelOnly: "อ้างอิงเฉพาะรุ่น",
    compareMore: "เทียบกับแบรนด์อื่น",
    compareAll: "เลือกทั้งหมด",
    compareClear: "ล้างตัวเลือก",
    compareTitle: "เปรียบเทียบไซซ์",
    compareHint: "เลือกแบรนด์เพื่อดูรายละเอียด",
    compareFailed: "โหลดผลไม่ได้ ลองอีกครั้ง",
    compareBody: "แบรนด์นี้ต้องใช้สัดส่วนร่างกาย",
    sizingModeLabel: "จะหาไซส์ยังไง",
    sizingModeMeasure: "วัดจากตัว",
    sizingModeKnown: "เทียบจากไซส์ที่ใส่ได้",
    knownFitIntro: "ใส่แบรนด์หนึ่งได้ไซส์ M แต่อีกแบรนด์อาจเป็น S เลือกแบรนด์ที่ใส่พอดีอยู่แล้ว ระบบจะบอกว่าแบรนด์ที่อยากซื้อควรเป็นไซส์ไหน",
    knownBrandLabel: "แบรนด์ที่ใส่ได้พอดี",
    knownSizeLabel: "ไซส์ที่ใส่ได้",
    knownSizeEmpty: "ยังไม่มีตารางไซส์ในหมวดนี้",
    knownFitResult: (brand, size) => `เทียบจาก ${brand} ไซส์ ${size} ที่ใส่ได้อยู่แล้ว`,
    knownCompareCaption: "ช่วงจากตารางไซส์ของแต่ละแบรนด์ หน่วยเซนติเมตร",
    bodyMeasurements: "สัดส่วนของคุณ",
    optionalMeasurements: "ไม่จำเป็นต้องกรอกทุกช่อง ระบบจะใช้เฉพาะข้อมูลที่กรอก",
    ocrLabel: "อ่านตัวเลขจากรูป",
    ocrHelp: "อัปโหลดรูปตารางไซส์ ป้าย หรือสายวัด ระบบอ่านเฉพาะตัวเลขที่มีป้ายกำกับ และไม่เก็บรูป",
    ocrReading: "กำลังอ่านรูป",
    ocrNone: "ไม่พบตัวเลขที่มีป้ายกำกับในรูป จึงยังไม่เลือกไซส์",
    ocrUsed: fields => `อ่านได้ ${fields} ระบบใช้เฉพาะตัวเลขนี้`,
    ocrAmbiguous: fields => `${fields} มีหลายค่าในรูป จึงไม่ใช้ช่องนั้น`,
    ocrBadImage: "อ่านรูปนี้ไม่ได้ ลองรูปที่ตัวเลขชัดกว่านี้",
    ocrBusy: "อ่านรูปถี่เกินไป รอประมาณหนึ่งนาทีแล้วลองใหม่",
    ocrTooBig: "รูปต้องมีขนาดไม่เกิน 4 MB",
    ocrMissing: "เครื่องนี้ยังไม่มีโปรแกรมอ่านตัวอักษรในรูป",
    howToMeasure: "วิธีวัด",
    guideStepsHeading: "ขั้นตอนการวัด",
    guideMoreLinks: "แหล่งอ้างอิง",
    measureGuide: "วัดรอบอก รอบเอว และรอบสะโพก โดยให้สายวัดแนบลำตัวแต่ไม่รัดแน่น",
    heightLabel: "ส่วนสูง",
    chestLabel: "รอบอก",
    chestWomenLabel: "รอบอก",
    bustLabel: "รอบอก (Bust)",
    waistLabel: "รอบเอว",
    hipLabel: "รอบสะโพก",
    guideKindBody: "ตารางอ้างอิง: รอบร่างกาย (body measurements)",
    guideKindGarment: "ตารางอ้างอิง: ขนาดเสื้อผ้าราบบนพื้น (flat garment)",
    guideKindFoot: "วัดความยาวเท้า (มาตรฐาน Mondopoint)",
    guideOfficialChartLink: "ตารางที่นำเข้าในแอป (หมวดนี้)",
    guideBrandMeasureLink: "วิธีวัดตามไกด์แบรนด์",
    measureHintNoChart: "ยังไม่มีตารางยืนยันในหมวดนี้ — ใช้วิธีวัดด้านล่างหรือลิงก์แบรนด์ก่อนสั่งซื้อ",
    matchNoteBody: "กรอกค่าร่างกายตามขั้นตอน — ระบบเทียบกับตารางที่นำเข้าในหมวดนี้",
    matchNoteGarmentZara: "ตารางนี้ใช้ขนาดของเสื้อผ้า: ให้กรอกรอบร่างกายตามด้านล่าง ระบบปรับ ease ก่อนเทียบกับตาราง",
    matchNoteGarmentFlat: "กรอกตัวเลขจาก Product Measurements บนหน้าสินค้าโดยตรง — ไม่ปรับ ease",
    measurementInputLabel: "ค่าที่กรอกในฟอร์ม",
    measurementInputBody: "รอบร่างกาย (ระบบปรับ ease ให้)",
    measurementInputGarment: "ขนาดเสื้อราบจากหน้าสินค้า (cm)",
    measurementInputBodyShoe: "ความยาวเท้าที่วัดเอง (ส้น → ปลายนิ้ว)",
    measurementInputGarmentShoe: "ความยาวจาก Product Measurements บนหน้าสินค้า",
    matchNoteFootZara: "Zara รองเท้า: ตารางเป็นความยาวชิ้นจากหน้าสินค้า — เลือกโหมดให้ตรงกับค่าที่กรอก",
    guideFootZara1: "วัดเท้าตัวเอง: ยืนพื้นราบ แล้ววัดส้นถึงนิ้วยาวสุด (cm)",
    guideFootZara2: "เทียบกับความยาวที่ Zara แสดงใน Product Measurements ของรุ่นนั้น",
    guideFootZaraProduct1: "คัดลอกความยาว (cm) จาก Product Measurements บนหน้ารองเท้า Zara ที่เลือก",
    guideFigureShoeInsole: "รองเท้ามุมด้านข้าง: ความยาวด้านใน (แถบส้ม) ตามหน้าสินค้า",
    resultInputBody: ease => `ใช้รอบร่างกาย (+ ease ${ease} cm เมื่อเทียบตารางราบ)`,
    resultInputGarmentFlat: "ใช้ขนาดราบจากตารางสินค้า (ไม่ปรับ ease)",
    guideGarmentZaraFlat1: "ใช้รอบอก เอว หรือสะโพกของเสื้อผ้าตามที่ระบุในตารางสินค้า",
    guideGarmentZaraFlat2: "ถ้าหน้าแสดงครึ่งรอบอก (half) ให้คูณ 2 ก่อนกรอก — ต้องตรงกับตารางสินค้านั้น",
    guideFigureBody: "แผนภาพวัดรอบร่างกาย",
    guideFigureGarment: "เสื้อวางราบ: วัดความกว้างลำตัวและความยาวชิ้น",
    guideFigureFoot: "แผนภาพวัดความยาวเท้า",
    legendChest: "รอบอก",
    legendWaist: "รอบเอว",
    legendHip: "รอบสะโพก",
    legendGarmentWidth: "ความกว้าง (รอบอกราบ)",
    legendGarmentLength: "ความยาวชิ้น",
    legendFootLength: "ความยาวเท้า",
    legendInsoleLength: "ความยาวด้านในรองเท้า",
    measureGuideIntroCollapsed: "ไดอะแกรม ขั้นตอน และลิงก์ตามแบรนด์",
    measureGuideIntroCollapsedFoot: "วิธีวัดความยาวเท้าและลิงก์ตามแบรนด์",
    measureGuideToggleLabel: "เปิดหรือปิดวิธีวัด",
    measureGuideStepsEmpty: "กำลังโหลดวิธีวัด…",
    matchNoteFoot: "วัดความยาวเท้าเป็นเซนติเมตร แล้วเทียบกับตารางรองเท้าของแบรนด์",
    matchNoteFootGarment: "บางตารางรองเท้าอ้างถึงความยาวชิ้น — ยังกรอกความยาวเท้าจริงเหมือนเดิม",
    guideBodyStandard1: "สวมชุดชั้นในบางๆ ยืนตรง ผ่อนคลายหายใจตามปกติ",
    guideBodyStandard2: "รอบอก: วัดรอบส่วนที่กว้างที่สุดของหน้าอก สายวัดขนานพื้น",
    guideBodyStandard3: "รอบเอว: วัดรอบเอวตามธรรมชาติ (มักอยู่เหนือสะดือเล็กน้อย) — รอบสะโพก: บริเวณกว้างที่สุดของสะโพก",
    guideBodyNikeWomen1: "ตามตาราง Nike สำหรับท่อนบนผู้หญิง: ใช้รอบ Bust (กว้างสุดของหน้าอก) ไม่ใช่ขนาดใต้อ两臂",
    guideBodyNikeWomen2: "รอบเอว: วัดบริเวณเอวตามธรรมชาติ — รอบสะโพก: กว้างสุดที่สะโพก",
    guideBodyNikeWomen3: "ถ้ามีทั้งสามค่า จะได้คำแนะนำที่มั่นใจกว่า",
    guideBodyNikeMen1: "ตามตาราง Nike ท่อนบนผู้ชาย: วัดรอบอกรอบส่วนที่กว้างที่สุดของหน้าอกหรือรอบหลัง",
    guideBodyNikeMen2: "รอบเอวและรอบสะโพกวัดแนบผิว ไม่ดึงสายแน่น",
    guideBodyAdidas1: "Adidas ใช้ค่ารอบร่างกาย — วัดยืนตรง สายวัดระดับกันเองทั้งตัว",
    guideBodyUniqlo1: "Uniqlo ใช้มิติร่างกาย (body / ヌード寸法 ในภูมิภาคบางตลาด) ไม่ใช่ขนาดเสื้อราบ",
    guideBodyUniqlo2: "ส่วนสูงช่วยเลือกความยาวเสื้อ/กางเกง — รอบอก/เอว/สะโพกเป็นหลักสำหรับไซต์",
    guideBodyLevis1: "Levi's กางเกง: รอบเอววัดตรงตำแหน่งที่กางเกงจะพาด (มักต่ำกว่าเอวธรรมชาติเล็กน้อย)",
    guideBodyLevis2: "รอบสะโพก (seat): วัดรอบกว้างสุดที่สะโพกและต้นขา",
    guideBodyHm1: "H&M: ใช้มิติร่างกายมาตรฐาน — วัดรอบอก เอว สะโพกตามแนวรอบตัว",
    guideBodyCos1: "COS: วัดรอบร่างกายแนบผิว สอดคล้องกับไกด์ไซต์ทางการของแบรนด์",
    guideBodyZaraFallback1: "หมวดนี้ยังไม่มีตารางยืนยันในแอป — ใช้วิธีวัดรอบร่างกายมาตรฐานจนกว่าจะมีตารางนำเข้า",
    guideBodyAsicsWomen1: "ASICS เสื้อผู้หญิง: ตารางมักเรียก Bust — วัดรอบกว้างสุดของหน้าอก",
    guideBodyPuma1: "Puma: วัดรอบร่างกายตามไกด์ทางการ — รอบอก เอว สะโพกในแนวรอบตัว",
    guideGarmentZara1: "ตารางสินค้าใช้ขนาดของเสื้อผ้า เช่น รอบอกเต็ม",
    guideGarmentZara2: "ในฟอร์มนี้ให้กรอกรอบร่างกายจริงของคุณ (ไม่ใช่ขนาดชิ้น) ตามขั้นตอนด้านล่าง",
    guideGarmentZara3: "ระบบจะปรับค่า ease ก่อนเทียบกับตาราง flat ของสินค้า",
    guideFootStandard1: "ยืนบนพื้นแข็ง แบกน้ำหนักตามปกติ (ไม่เหยียบส้นเท้าลงแรง)",
    guideFootStandard2: "วัดจากส้นเท้าถึงปลายนิ้วที่ยาวที่สุด — เย็นบ่ายมักยาวกว่า",
    guideFootStandard3: "ทายร่างเท้าบนกระดาษหรือดูไดอะแกรมซ้าย แล้วใส่ความยาวเป็นเซนติเมตรในช่องด้านล่าง",
    guideFootGarment1: "ตารางบางรุ่นอ้างถึงความยาวชิ้นรองเท้า — ให้วัดเท้าจริงแล้วกรอกความยาวที่ใช้สวม",
    guideFootNike1: "Nike: วัดความยาวเท้าตามไกด์ size & fit — ยืนตรง ใช้เท้าที่ใหญ่กว่าถ้าวัดสองข้างไม่เท่า",
    guideFootAdidas1: "Adidas: วัดความยาวจากส้นถึงนิ้วยาวสุด ตรงกับตารางรองเท้าทางการ",
    guideFootNewBalance1: "New Balance: ความยาวเท้าเป็นหลัก — ความกว้างขึ้นกับรุ่น (ไม่กรอกในฟอร์มนี้)",
    guideFootAsics1: "ASICS: วัดความยาวเท้าตามไกด์รองเท้าญี่ปุ่น/สากลของแบรนด์",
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
    sourcesIntro: "เช็คแบรนด์ · หมวดที่ใช้แนะนำไซต์ · ลิงก์ต้นทาง",
    sourcesIntroCollapsed: "ลิงก์ทางการและหมวดที่นำเข้าในระบบ",
    sourcesToggleLabel: "เปิดหรือปิดแหล่งอ้างอิงข้อมูล",
    sourcesKpiBrandsShort: "แบรนด์",
    sourcesLead: "สรุปว่าแบรนด์ไหนใช้แนะนำไซต์ใน SizeMate ได้แล้ว และลิงก์ทางการไหนให้เปิดตรวจก่อนซื้อ",
    sourcesKpiBrands: "แบรนด์ที่แนะนำได้",
    sourcesLegendImported: "= นำเข้าและใช้คำนวณใน SizeMate แล้ว",
    sourcesLegendLink: "= เปิดตรวจที่เว็บแบรนด์เอง",
    sourcesFilterAll: "ทั้งหมด",
    sourcesFilterImported: "แนะนำได้",
    sourcesFilterLinks: "ลิงก์อย่างเดียว",
    sourcesSlotsLabel: "หมวดในระบบ",
    sourcesTabImported: "ใช้แนะนำไซต์",
    sourcesTabOfficial: "ลิงก์ทางการ",
    sourcesImportedEmpty: "ยังไม่มีตารางที่นำเข้า — ใช้แท็บลิงก์ทางการเพื่อตรวจเอง",
    coverageSlotTotal: "หมวดมาตรฐาน",
    sourcesFilterLabel: "ค้นหาแบรนด์",
    sourcesFilterPlaceholder: "พิมพ์ชื่อแบรนด์ เช่น Nike",
    verifiedChartsTotal: "ตารางที่ยืนยันในระบบ",
    officialLinksTotal: "ลิงก์ทางการที่รวบรวม",
    officialCatalogTitle: "ลิงก์ทางการตามหมวด",
    officialSupplementTitle: "ลิงก์เพิ่มเติม",
    catalogColumnCategory: "หมวด",
    catalogColumnStatus: "สถานะ",
    catalogStatusImported: "นำเข้าแล้ว",
    catalogStatusLinkOnly: "ลิงก์อ้างอิง",
    coverageTableTitle: "ภาพรวมตารางที่นำเข้าแล้ว",
    coverageLegendVerified: "ยืนยันแล้ว",
    coverageLegendMissing: "ยังไม่มีในระบบ",
    coverageTopsMen: "เสื้อ · ชาย",
    coverageTopsWomen: "เสื้อ · หญิง",
    coveragePantsMen: "กางเกง · ชาย",
    coveragePantsWomen: "กางเกง · หญิง",
    coverageDressWomen: "เดรส · หญิง",
    coverageShoesMen: "รองเท้า · ชาย",
    coverageShoesWomen: "รองเท้า · หญิง",
    inAppChartsTitle: "ตารางใน SizeMate",
    officialPagesTitle: "หน้าตารางทางการที่ตรวจดู",
    researchOverviewTitle: "ความคืบหน้าการตรวจสอบ",
    researchOverviewBody: "ตารางที่ยืนยันจากเว็บทางการถูกใช้แนะนำไซต์แล้ว แบรนด์ที่ยังไม่มีตารางร่างกายจะไม่ถูกแนะนำ และข้อมูลตัวอย่างจะไม่ถูกใช้",
    researchPartialCount: "พบข้อมูลบางหมวด",
    researchCheckedCount: "ตรวจแล้ว แต่ยังยืนยันตารางไม่ได้",
    researchPendingCount: "ยังไม่มีผลยืนยัน",
    researchPartialStatus: "พบข้อมูลบางหมวด",
    researchCheckedStatus: "ตรวจแล้ว · ยังยืนยันไม่ได้",
    researchPendingStatus: "ยังไม่มีผลยืนยัน",
    researchEvidenceTitle: "ผลการค้นคว้า",
    researchNikeDetail: "ตาราง Nike size-fit ครบทุกหมวดมาตรฐานแล้ว (เสื้อ กางเกง เดรส รองเท้า) โดยแปลงช่วงนิ้วเป็นเซนติเมตรจากหน้าทางการ",
    researchNewBalanceDetail: "ตารางรองเท้า US (เซนติเมตร) และเสื้อผ้า/เดรสจากหน้าสเปนที่มีคอลัมน์เซนติเมตรถูกใช้แนะนำไซต์ครบ 7 หมวดแล้ว ตารางเสื้อผ้า US ไม่ระบุหน่วยจึงไม่ถูกใช้",
    researchAsicsDetail: "ตารางกางเกง US (นิ้ว→เซนติเมตร) รองเท้า US และเสื้อ/เดรสผู้หญิงที่ระบุเซนติเมตรจาก ASICS NZ ถูกใช้แนะนำไซต์ครบ 7 หมวดแล้ว (เดรสใช้ตารางเสื้อผู้หญิงเดียวกับ Adidas)",
    researchAdidasDetail: "ตารางเสื้อ กางเกง เดรส และรองเท้าผู้ชายและผู้หญิงจาก adidas US ถูกใช้แนะนำไซต์แล้ว (เดรสใช้ตารางมาตรฐานผู้หญิงเดียวกับเสื้อ)",
    researchHmDetail: "ตารางเสื้อ กางเกง เดรส และรองเท้าจาก H&M ที่ระบุเซนติเมตรถูกใช้แนะนำไซต์ครบ 7 หมวดแล้ว",
    researchPumaDetail: "ตารางสัดส่วนเสื้อ กางเกง และเดรสจาก PUMA Australia และตารางรองเท้าที่ระบุ Length cm ถูกใช้แนะนำไซต์ครบ 7 หมวดแล้ว",
    researchUniqloDetail: "ตารางヌード寸法และรองเท้าญี่ปุ่น (対応サイズ = ความยาวเท้า cm) ครบ 7 หมวดแล้ว — รองเท้าอ้างอิงตารางสินค้าทางการ รุ่นอื่นอาจต่างกัน หน้าไทยยังเข้าไม่ได้",
    researchZaraDetail: "ครบ 7 หมวดจาก Product Measurements บนหน้าสินค้าตัวอย่าง (เสื้อผ้า flat cm / รองเท้า usable length cm) — ไม่มีตารางร่างกายกลาง แต่ละ SKU อาจต่างกัน",
    researchCosDetail: "ตารางเสื้อผ้า cm จากญี่ปุ่น รองเท้าผู้หญิงจากไทย และรองเท้าผู้ชายจาก UAE ครบ 7 หมวดแล้ว แนะนำเทียบหน้าสินค้าด้วย",
    researchLevisDetail: "ตารางเสื้อ กางเกง เดรส และรองเท้าจาก Levi's US ถูกใช้แนะนำไซต์แล้ว (รองเท้าใช้คอลัมน์ mm/JP บนหน้าทางการ)",
    researchWarrixDetail: "รอบอกของเสื้อเชียร์ทีมชาติไทย 2024/25 รุ่น WA-243FBATH53 แปลงจากนิ้วเป็นเซนติเมตร",
    researchWarrixSource: "ตารางเสื้อเชียร์ 2024/25",
    researchNanyangDetail: "ช่วงความยาวเท้าสำหรับรองเท้าแตะ KHYA รุ่นปี 2562",
    researchNanyangSource: "ตารางรองเท้าแตะ KHYA",
    researchMujiDetail: "ตารางตัวเปล่าเซนติเมตรจาก FAQ ญี่ปุ่นใช้กับเสื้อ กางเกง และเดรสแล้ว รองเท้าใช้ตาราง MUJI US",
    researchGuDetail: "ตารางตัวเปล่าญี่ปุ่นใช้กับเสื้อและเดรส กางเกงผู้ชายใช้ช่วงเอวที่ปรับในปี 2026 รองเท้าอิงรุ่น High Top Sneakers และ Oxford ของ GU US",
    researchGapDetail: "ตาราง Gap UK ที่พิมพ์เซนติเมตรคู่กับนิ้วใช้กับเสื้อ กางเกง และเดรสแล้ว รองเท้าใช้ตาราง Gap Japan",
    researchDecathlonDetail: "ตาราง Decathlon US ครบ 7 หมวด เสื้อผ้าแปลงจากนิ้วที่หน้าเว็บระบุ รองเท้าใช้คอลัมน์เซนติเมตรที่พิมพ์ไว้ กางเกงใช้คอลัมน์สะโพกล่าง",
    researchLacosteDetail: "ตาราง Lacoste US ครบ 7 หมวด จากแถวเซนติเมตรที่พิมพ์คู่กับนิ้ว ทั้งเสื้อผ้าและรองเท้า",
    researchCheckedDetail: "ตรวจหน้าเว็บทางการแล้ว แต่ยังเข้าถึงหรือยืนยันตารางขนาดที่ตรงหมวดไม่ได้ จึงยังไม่นับเป็นข้อมูลยืนยัน",
    researchPendingDetail: "ยังไม่มีบันทึกที่ยืนยันตารางจากแหล่งทางการสำหรับแบรนด์นี้",
    researchNoOfficialLinks: "ยังไม่มีลิงก์ทางการที่บันทึกสำหรับแบรนด์นี้",
    researchDataImported: "ตารางที่ยืนยันแล้วด้านบนถูกใช้แนะนำไซต์ หมวดที่ยังไม่มีตารางทางการจะไม่ถูกแนะนำ",
    researchDataNotImported: "ผลค้นคว้ายังไม่ถูกนำเข้าเป็นข้อมูลสำหรับการแนะนำไซต์ ตารางที่มีในระบบยังเป็นข้อมูลตัวอย่าง",
    researchNikeHubSource: "ศูนย์รวมตารางไซต์ Nike",
    researchNewBalanceApparelSource: "ตารางเสื้อผ้า — US (ไม่ระบุหน่วย)",
    researchNewBalanceShoesSource: "ตารางรองเท้า — US",
    researchNewBalanceEsApparelSource: "ตารางเสื้อผ้า — สเปน (เซนติเมตร)",
    researchAsicsUsSource: "ตารางไซซ์ — US (หน่วยนิ้ว)",
    researchAsicsUkSource: "คู่มือไซซ์ — UK (ไม่ระบุหน่วย)",
    researchAsicsNzSource: "คู่มือไซซ์ — NZ (เซนติเมตร)",
    researchAdidasMenTopsSource: "เสื้อผู้ชาย — US",
    researchAdidasWomenTopsSource: "เสื้อผู้หญิง — US",
    researchAdidasMenPantsSource: "กางเกงผู้ชาย — US",
    researchAdidasWomenPantsSource: "กางเกงผู้หญิง — US",
    researchAdidasMenShoesSource: "รองเท้าผู้ชาย — US",
    researchAdidasWomenShoesSource: "รองเท้าผู้หญิง — US",
    researchAdidasWomenDressSource: "เดรสและกระโปรงผู้หญิง — US",
    researchAdidasHubSource: "ศูนย์รวมตารางไซต์ — US",
    researchZaraThSource: "What's My Size — ไทย",
    researchZaraMySizeSource: "What's My Size — ทางการ",
    researchZaraDressGarmentSource: "นำเข้าแล้ว: เดรส (flat garment cm)",
    researchZaraTopsGarmentSource: "นำเข้าแล้ว: เสื้อผู้หญิง (flat garment cm)",
    researchZaraPantsGarmentSource: "นำเข้าแล้ว: กางเกงผู้หญิง (flat garment cm)",
    researchZaraMenTopsGarmentSource: "นำเข้าแล้ว: เสื้อผู้ชาย (flat garment cm)",
    researchZaraMenPantsGarmentSource: "นำเข้าแล้ว: กางเกงผู้ชาย (flat garment cm)",
    researchZaraWomenShoesGarmentSource: "นำเข้าแล้ว: รองเท้าผู้หญิง (usable length cm)",
    researchZaraMenShoesGarmentSource: "นำเข้าแล้ว: รองเท้าผู้ชาย (usable length cm)",
    researchCosJpApparelSource: "ตารางไซต์เสื้อผ้า (cm) — ญี่ปุ่น",
    researchCosThShoesSource: "ตารางรองเท้าผู้หญิง (cm) — ไทย",
    researchCosAeMenShoesSource: "ตารางรองเท้าผู้ชาย (cm) — UAE",
    researchCosUsSource: "ตารางไซต์ — US",
    researchMujiMenSource: "ตารางตัวผู้ชาย — FAQ ญี่ปุ่น",
    researchMujiWomenSource: "ตารางตัวผู้หญิง — FAQ ญี่ปุ่น",
    researchGuMenSource: "ตารางตัวผู้ชาย — ญี่ปุ่น",
    researchGuWomenSource: "ตารางตัวผู้หญิง — ญี่ปุ่น",
    researchGuPantsSource: "กางเกงผู้ชาย ปรับช่วงเอวปี 2026",
    researchGapUkSource: "ตารางไซส์ — UK (มีคอลัมน์ซม.)",
    researchDecathlonSource: "ตารางไซส์ — US (เสื้อผ้าเป็นนิ้ว รองเท้ามีซม.)",
    researchLacosteSource: "ตารางไซส์ — US (มีแถวเซนติเมตร)",
    researchLevisUsSource: "ตารางไซต์เสื้อผ้าและกางเกง — US",
    researchLevisHelpSource: "คู่มือไซต์สินค้า — Levi's Help",
    researchHmWomenSource: "ตารางผู้หญิง — H&M อินโดนีเซีย",
    researchHmMenSource: "ตารางผู้ชาย — H&M UAE",
    researchHmUsSource: "ศูนย์ตารางไซต์ — US",
    researchPumaAuSource: "ตารางสัดส่วนเสื้อผ้า — ออสเตรเลีย",
    researchPumaUsShoesSource: "ตารางรองเท้า — US",
    researchPumaEuShoesSource: "ตารางรองเท้า — EU",
    researchNikeWomenTopsSource: "เสื้อผู้หญิง — US",
    researchNikeMenTopsSource: "เสื้อผู้ชาย — US",
    researchNikeMenPantsSource: "กางเกงผู้ชาย — US",
    researchNikeWomenPantsSource: "กางเกงผู้หญิง — US",
    researchNikeWomenDressSource: "เดรสผู้หญิง — US",
    researchNikeMenShoesSource: "รองเท้าผู้ชาย — US",
    researchNikeWomenShoesSource: "รองเท้าผู้หญิง — US",
    researchUniqloThFaqSource: "วิธีดูตารางไซต์ — ไทย",
    researchUniqloUsFaqSource: "วิธีเลือกไซต์ — US",
    researchUniqloMeasurementSource: "ไกด์ความยาวตามส่วนสูง — ไทย",
    researchUniqloThMenChartSource: "ตารางไซต์ผู้ชาย — ไทย",
    researchUniqloThWomenChartSource: "ตารางไซต์ผู้หญิง — ไทย",
    researchUniqloJpMenDimensionSource: "ヌード寸法 (สัดส่วนร่างกาย) — ญี่ปุ่น",
    researchUniqloJpWomenDimensionSource: "ヌード寸法 (สัดส่วนร่างกาย) — ญี่ปุ่น",
    researchUniqloJpShoeSizeSource: "ตารางรองเท้า (対応サイズ cm) — ญี่ปุ่น",
    appDataStatusLabel: "สถานะข้อมูลในระบบ",
    appChartVerified: "มีตารางที่ยืนยันแล้ว",
    appChartSample: "ข้อมูลตัวอย่าง · ไม่ใช้แนะนำไซต์",
    appChartMissing: "ยังไม่มีตารางที่ยืนยัน",
    partialSampleNote: "หมวดอื่นยังเป็นข้อมูลตัวอย่าง และไม่ได้อ้างอิงจากลิงก์ด้านบน",
    viewSourceChart: "ดูตารางต้นทาง",
    sourceLinkDisclaimer: "ตารางที่ยืนยันแล้วเท่านั้นที่ใช้แนะนำไซต์ — ลิงก์อื่นเป็นข้อมูลอ้างอิงจากเว็บแบรนด์",
    footerText: "SizeMate · ช่วยให้เลือกไซต์ได้มั่นใจขึ้น",
    footerAuthor: "โค้ดต้นทางโดย Kitipong Janpeng",
    footerTemplate: "เทมเพลต",
    brandLogoDisclaimer: "โลโก้และเครื่องหมายการค้าเป็นของเจ้าของแต่ละแบรนด์ ใช้เพื่อระบุตัวตนเท่านั้น ไม่ได้เป็นการรับรอง",
    converterHeading: "แปลงไซต์รองเท้า",
    converterIntro: "เลือกภูมิภาคและไซต์ต้นทาง ผลเทียบจะแสดงในการ์ดด้านล่าง",
    convertRegionLabel: "ภูมิภาคต้นทาง",
    convertSizeLabel: "ไซต์ต้นทาง",
    convertPrivacy: "การเทียบนี้ใช้ค่ามาตรฐานทั่วไป และค่าของแต่ละแบรนด์อาจต่างออกไป",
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
    measurementTypeBody: "ตารางร่างกาย (body)",
    measurementTypeGarment: "ตารางเสื้อผ้าราบ (garment) — เปรียบเทียบกับขนาดชิ้น ไม่ใช่รอบร่างกายโดยตรง",
    sampleWarning: "ข้อมูลนี้เป็นตัวอย่างสำหรับทดลองใช้ ไม่ใช่ตารางไซต์ที่แบรนด์รับรอง",
    noGoodFit: "ไม่พบไซต์ที่พอดี",
    easeNotStatedWorn: (brand, size) => `${brand} ${size} เป็นขนาดเสื้อผ้า และแหล่งไม่ได้ระบุ ease จึงไม่ประมาณรอบร่างกาย และไม่นำไปเทียบแบรนด์อื่น`,
    easeNotStatedTarget: brand => `ตาราง ${brand} เป็นขนาดเสื้อผ้า และแหล่งไม่ได้ระบุ ease จึงไม่ประมาณจากรอบร่างกาย`,
    publishedSizeColumn: "ไซส์",
    publishedRangeHeading: "ช่วงที่ตีพิมพ์ (cm)",
    pointedSize: size => `แถวที่ตรงกับตัวเลขที่กรอก: ${size}`,
    thisRow: "แถวนี้",
    moreMeasures: "ในแถวนี้ยังเว้นอยู่",
    edgeBelow: (label, cm) => `${label} ต่ำกว่าขอบล่าง ${cm} cm`,
    edgeAbove: (label, cm) => `${label} สูงกว่าขอบบน ${cm} cm`,
    edgeExact: label => `${label} ตรงกับค่าที่ตีพิมพ์`,
    edgeOnLow: label => `${label} อยู่ที่ขอบล่างของช่วง`,
    edgeOnHigh: label => `${label} อยู่ที่ขอบบนของช่วง`,
    edgeInside: (label, low, high) => `${label} อยู่ในช่วง ห่างขอบล่าง ${low} cm และขอบบน ${high} cm`,
    edgeEaseBasis: cm => `ระยะนี้เทียบหลังจากบวก ease ที่แหล่งระบุ ${cm} cm`,
    edgeFitBasis: cm => `ความชอบไซส์เลื่อนตัวเลขไป ${cm} cm`,
    betweenSizes: (first, second) => `อยู่ระหว่างไซต์ ${first} และ ${second}`,
    errorHeading: "ไม่สามารถแนะนำไซต์ได้",
    errorBrandNotFound: "ไม่พบแบรนด์ที่เลือก",
    errorChartNotFound: "ไม่พบตารางไซต์ที่ตรวจสอบแล้วสำหรับแบรนด์และหมวดสินค้านี้",
    errorKnownChart: "แบรนด์ที่ใส่ได้ยังไม่มีตารางในหมวดนี้",
    errorKnownSize: "ไม่พบไซส์นี้ในตารางของแบรนด์ที่ใส่ได้",
    errorFootLength: "ความยาวเท้าต้องอยู่ระหว่าง 10–40 เซนติเมตร",
    errorHeight: "ส่วนสูงต้องอยู่ระหว่าง 50–250 เซนติเมตร",
    errorSizeRange: "ไซส์ต้นทางอยู่นอกช่วง ตรวจภูมิภาคและหน่วยอีกครั้ง (KR และ CN ใช้ มม.)",
    errorBodyRange: "รอบอก เอว และสะโพกต้องอยู่ระหว่าง 40–200 ซม.",
    errorPositive: "สัดส่วนต้องเป็นตัวเลขที่มากกว่า 0",
    errorNumeric: "กรุณากรอกตัวเลขสำหรับไซต์",
    insufficientMeasurements: "ข้อมูลที่มีไม่พอสำหรับเทียบไซซ์ ลองเพิ่มสัดส่วนตามคู่มือหรือเลือกแบรนด์ที่มีตารางละเอียดขึ้น",
    outsideChart: "ไม่พบไซซ์ใกล้เคียงในตารางนี้ ลองตรวจหน่วยวัดหรือเลือกแบรนด์อื่น",
    sizeUnavailable: "ไม่ระบุ",
    usMen: "US (ผู้ชาย)",
    usWomen: "US (ผู้หญิง)",
    jpCm: "JP (ซม.)",
    mondopoint: "มอนโดพอยต์ (มม.)",
  },
  en: {
    documentTitle: "SizeMate — Clothing and Shoe Size Finder",
    skipToForm: "Skip to measurements",
    pagePretitle: "Size guide",
    pageTitle: "Find the right fit for you",
    pageSubtitle: "Enter your measurements to see size recommendations from each brand's chart.",
    productTypes: "Clothing and shoes",
    categoryTabsLabel: "Choose a product category",
    clothingTab: "Clothing",
    shoes: "Shoes",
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
    unitLabel: "Measurement unit",
    centimeters: "Centimeters (cm)",
    inches: "Inches (in)",
    millimeters: "Millimeters (mm)",
    brandLabel: "Brand to buy",
    modelOnly: "Model reference only",
    compareMore: "Compare with other brands",
    compareAll: "Select all",
    compareClear: "Clear selection",
    compareTitle: "Size comparison",
    compareHint: "Select a brand for details",
    compareFailed: "Could not load results. Try again.",
    compareBody: "This brand requires body measurements.",
    sizingModeLabel: "How to find your size",
    sizingModeMeasure: "Measure yourself",
    sizingModeKnown: "From a size that fits",
    knownFitIntro: "A medium in one brand can be a small in another. Pick a brand you already wear, and we'll suggest the size for the brand you want to buy.",
    knownBrandLabel: "Brand that already fits",
    knownSizeLabel: "Size that fits",
    knownSizeEmpty: "No size chart for this category yet",
    knownFitResult: (brand, size) => `Based on ${brand} size ${size} that already fits`,
    knownCompareCaption: "Ranges from each brand's size chart, in centimetres",
    bodyMeasurements: "Your measurements",
    optionalMeasurements: "You don't need to fill in every field. Only entered values are used.",
    ocrLabel: "Read numbers from a photo",
    ocrHelp: "Upload a size chart, tag, or tape photo. Only labelled numbers are read, and the photo is not stored.",
    ocrReading: "Reading the photo",
    ocrNone: "No labelled number was found, so no size was chosen.",
    ocrUsed: fields => `Read ${fields}. Only these numbers are used.`,
    ocrAmbiguous: fields => `${fields} appeared more than once, so those fields were left out.`,
    ocrBadImage: "This photo could not be read. Try a sharper picture of the numbers.",
    ocrBusy: "Too many image reads. Wait about a minute and try again.",
    ocrTooBig: "The photo must be 4 MB or smaller.",
    ocrMissing: "This computer has no program that can read text in a photo.",
    howToMeasure: "How to measure",
    guideStepsHeading: "Steps",
    guideMoreLinks: "References",
    measureGuide: "Measure your chest, waist, and hips with the tape level and snug, but not tight.",
    heightLabel: "Height",
    chestLabel: "Chest",
    chestWomenLabel: "Chest",
    bustLabel: "Bust",
    waistLabel: "Waist",
    hipLabel: "Hips",
    guideKindBody: "Chart basis: body measurements",
    guideKindGarment: "Chart basis: flat garment dimensions",
    guideKindFoot: "Foot length (Mondopoint standard)",
    guideOfficialChartLink: "Imported chart used in this app (this slot)",
    guideBrandMeasureLink: "How to measure (brand guide)",
    measureHintNoChart: "No verified in-app chart for this slot — use the guide below or the brand link before buying.",
    matchNoteBody: "Enter body values below — we match the verified chart for this slot.",
    matchNoteGarmentZara: "This chart uses garment measurements — enter your body measurements; we apply ease before matching.",
    matchNoteGarmentFlat: "Enter numbers from the product’s Product Measurements — no ease adjustment.",
    measurementInputLabel: "What you enter in the form",
    measurementInputBody: "Body measurements (we apply ease)",
    measurementInputGarment: "Flat garment cm from the product page",
    measurementInputBodyShoe: "Your measured foot length (heel to toe)",
    measurementInputGarmentShoe: "Length from product Product Measurements",
    matchNoteFootZara: "Zara shoes: chart uses product-page length — pick the input mode that matches your number.",
    guideFootZara1: "Measure yourself: stand on a flat floor, heel to longest toe (cm).",
    guideFootZara2: "Compare with the length Zara lists in that product’s Product Measurements.",
    guideFootZaraProduct1: "Copy the cm length from Product Measurements on the Zara shoe PDP.",
    guideFigureShoeInsole: "Side sneaker: interior length (coral line) from the product page",
    legendChest: "Chest",
    legendWaist: "Waist",
    legendHip: "Hip",
    legendGarmentWidth: "Width (flat chest)",
    legendGarmentLength: "Garment length",
    legendFootLength: "Foot length",
    legendInsoleLength: "Interior shoe length",
    measureGuideIntroCollapsed: "Diagram, steps, and brand links",
    measureGuideIntroCollapsedFoot: "Foot measuring steps and brand links",
    measureGuideToggleLabel: "Expand or collapse how to measure",
    measureGuideStepsEmpty: "Loading measurement steps…",
    resultInputBody: ease => `Body input (+ ${ease} cm ease vs flat chart)`,
    resultInputGarmentFlat: "Flat product measurements (no ease)",
    guideGarmentZaraFlat1: "Use the garment chest, waist, or hip measurements listed on the product chart.",
    guideGarmentZaraFlat2: "If the page shows half-chest, multiply by 2 before entering — match that product.",
    guideFigureBody: "Body measurement diagram",
    guideFigureGarment: "Flat lay: measure body width and garment length",
    guideFigureFoot: "Foot length diagram",
    matchNoteFoot: "Enter foot length in cm to match this brand’s shoe chart.",
    matchNoteFootGarment: "Some shoe pages list insole/last length — still enter your actual foot length here.",
    guideBodyStandard1: "Wear light underwear, stand straight, breathe normally.",
    guideBodyStandard2: "Chest: measure around the fullest part, tape parallel to the floor.",
    guideBodyStandard3: "Waist: natural waist — hips: fullest part of the seat/hips.",
    guideBodyNikeWomen1: "Nike women’s tops use Bust at the fullest part of the chest, not under the arms only.",
    guideBodyNikeWomen2: "Waist at natural waist; hip at the fullest point.",
    guideBodyNikeWomen3: "All three values improve confidence when present.",
    guideBodyNikeMen1: "Nike men’s tops: chest around the fullest part of chest/back.",
    guideBodyNikeMen2: "Waist and hip: tape snug, not tight.",
    guideBodyAdidas1: "Adidas body charts: stand straight; keep the tape level all around.",
    guideBodyUniqlo1: "Uniqlo uses body measurements (ヌード寸法 in some regions), not flat garment lay-flat numbers.",
    guideBodyUniqlo2: "Height helps length; chest/waist/hip drive alpha size.",
    guideBodyLevis1: "Levi’s jeans: waist where the waistband will sit (often slightly below natural waist).",
    guideBodyLevis2: "Seat/hip: fullest part across hips and upper thighs.",
    guideBodyHm1: "H&M: standard body circumferences for chest, waist, and hip.",
    guideBodyCos1: "COS: body measurements per the official size guide — tape close to skin.",
    guideBodyZaraFallback1: "No verified in-app chart for this slot yet — use standard body measuring until imported.",
    guideBodyAsicsWomen1: "ASICS women’s tops often label Bust — measure fullest chest.",
    guideBodyPuma1: "Puma: body measurements per brand guide — chest, waist, hip around the body.",
    guideGarmentZara1: "The product chart uses garment measurements such as full chest circumference.",
    guideGarmentZara2: "In this form, enter your real body measurements, not the garment numbers.",
    guideGarmentZara3: "We apply ease before comparing to the flat chart.",
    guideFootStandard1: "Stand on a hard floor with normal weight on the foot.",
    guideFootStandard2: "Heel to longest toe — feet are often longer later in the day.",
    guideFootStandard3: "Trace your foot on paper or follow the diagram, then enter centimetres in the field below.",
    guideFootGarment1: "If the product lists shoe piece length, still measure and enter your foot length.",
    guideFootNike1: "Nike: per size & fit — stand straight; use the longer foot if sizes differ.",
    guideFootAdidas1: "Adidas: heel to longest toe per the official shoe size chart.",
    guideFootNewBalance1: "New Balance: foot length drives size; width varies by model (not in this form).",
    guideFootAsics1: "ASICS: foot length per the brand’s official shoe fitting guide.",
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
    sourcesIntro: "Check brands, imported slots, and official links",
    sourcesIntroCollapsed: "Official links and imported categories",
    sourcesToggleLabel: "Expand or collapse data sources",
    sourcesKpiBrandsShort: "brands",
    sourcesLead: "See which brands power SizeMate recommendations and which official links to open before you buy.",
    sourcesKpiBrands: "Brands with imports",
    sourcesLegendImported: "= imported and used for recommendations",
    sourcesLegendLink: "= open on the brand site for reference",
    sourcesFilterAll: "All",
    sourcesFilterImported: "Recommendable",
    sourcesFilterLinks: "Links only",
    sourcesSlotsLabel: "slots in app",
    sourcesTabImported: "Used for recommendations",
    sourcesTabOfficial: "Official links",
    sourcesImportedEmpty: "Nothing imported yet — use the Official links tab to verify yourself.",
    coverageSlotTotal: "Standard slots",
    sourcesFilterLabel: "Search brands",
    sourcesFilterPlaceholder: "Type a brand name, e.g. Nike",
    verifiedChartsTotal: "Verified charts in SizeMate",
    officialLinksTotal: "Official links collected",
    officialCatalogTitle: "Official links by category",
    officialSupplementTitle: "Additional links",
    catalogColumnCategory: "Category",
    catalogColumnStatus: "Status",
    catalogStatusImported: "Imported",
    catalogStatusLinkOnly: "Reference link",
    coverageTableTitle: "Imported chart coverage",
    coverageLegendVerified: "Verified",
    coverageLegendMissing: "Not in app",
    coverageTopsMen: "Tops · men",
    coverageTopsWomen: "Tops · women",
    coveragePantsMen: "Pants · men",
    coveragePantsWomen: "Pants · women",
    coverageDressWomen: "Dress · women",
    coverageShoesMen: "Shoes · men",
    coverageShoesWomen: "Shoes · women",
    inAppChartsTitle: "Charts in SizeMate",
    officialPagesTitle: "Official pages reviewed",
    researchOverviewTitle: "Research progress",
    researchOverviewBody: "Verified charts from official sites are used for recommendations. Brands without a body chart are not recommended, and sample data is not used.",
    researchPartialCount: "Partial findings",
    researchCheckedCount: "Checked; charts not verified",
    researchPendingCount: "No verified findings yet",
    researchPartialStatus: "Partial findings",
    researchCheckedStatus: "Checked; not verified",
    researchPendingStatus: "No verified findings",
    researchEvidenceTitle: "Research findings",
    researchNikeDetail: "All seven Nike size-fit categories are used for recommendations, with inch ranges converted to centimeters from Nike's official charts.",
    researchNewBalanceDetail: "All seven slots use verified charts: US footwear with centimeters, and apparel/dresses from the Spain guide's centimeter table. The US apparel page does not state units and is not used.",
    researchAsicsDetail: "All seven ASICS slots use verified charts: US pants, NZ footwear and tops, and women's dresses from the NZ women's clothing table (same approach as Adidas).",
    researchAdidasDetail: "Adidas US tops, pants, dresses, and shoe charts for men and women are used. Dresses follow the standard women's tops body table.",
    researchHmDetail: "All seven H&M slots use verified centimeter charts from official size guides (including women's footwear).",
    researchPumaDetail: "All seven PUMA Australia slots are used, including dresses (same body table as apparel) and footwear with Length cm.",
    researchUniqloDetail: "All seven slots use Japan charts: nude body dimensions for apparel and an official footwear table (対応サイズ = foot length in cm). Footwear is product-specific; other models may differ. Thailand pages remain blocked.",
    researchZaraDetail: "All 7 slots use sample-product Product Measurements (apparel flat cm / shoes usable length cm) — no central body chart; other SKUs may differ.",
    researchCosDetail: "All seven COS slots use verified cm charts: Japan apparel, Thailand women's footwear, and UAE men's footwear. Check product pages when fits vary.",
    researchLevisDetail: "Levi's US tops, pants, dresses, and footwear charts are used for recommendations (shoe foot length from the official mm/JP columns).",
    researchWarrixDetail: "Garment chest for the 2024/25 Thailand Cheer Jersey WA-243FBATH53, converted from inches to centimetres.",
    researchWarrixSource: "2024/25 Cheer Jersey chart",
    researchNanyangDetail: "Foot-length ranges for the 2019 KHYA flip-flops.",
    researchNanyangSource: "KHYA flip-flop chart",
    researchMujiDetail: "MUJI's Japanese FAQ body chart in centimetres is used for tops, pants, and dresses. Shoes use the MUJI US size chart.",
    researchGuDetail: "GU Japan's nude chart is used for tops and dresses. Men's pants use the 2026 waist ranges. Shoes use the GU US High Top Sneakers and Oxford charts.",
    researchGapDetail: "The Gap UK guide's printed centimetre columns are used for tops, pants, and dresses. Shoes use the Gap Japan size guide.",
    researchDecathlonDetail: "All seven Decathlon US slots are used. Apparel inches are converted; shoe lengths use the printed centimetre column. Pants use the low-hip column.",
    researchLacosteDetail: "All seven Lacoste US slots use the centimetre rows printed beside the inch rows, for apparel and shoes.",
    researchCheckedDetail: "Official pages were checked, but a size chart for the relevant categories could not be accessed or verified, so these are not counted as verified findings.",
    researchPendingDetail: "There is no recorded finding that verifies a size chart from an official source for this brand.",
    researchNoOfficialLinks: "No official links have been recorded for this brand yet.",
    researchDataImported: "The verified charts above are used for recommendations. Categories without an official chart are not recommended.",
    researchDataNotImported: "These findings have not been imported into size recommendations. The charts currently in the app remain sample data.",
    researchNikeHubSource: "Nike size-fit hub",
    researchNewBalanceApparelSource: "Apparel chart — US (units unspecified)",
    researchNewBalanceShoesSource: "Footwear guide — US",
    researchNewBalanceEsApparelSource: "Apparel guide — Spain (centimeters)",
    researchAsicsUsSource: "Size charts — US (inches)",
    researchAsicsUkSource: "Size guide — UK (units unspecified)",
    researchAsicsNzSource: "Size guide — NZ (centimeters)",
    researchAdidasMenTopsSource: "Men's tops — US",
    researchAdidasWomenTopsSource: "Women's tops — US",
    researchAdidasMenPantsSource: "Men's pants — US",
    researchAdidasWomenPantsSource: "Women's pants — US",
    researchAdidasMenShoesSource: "Men's shoes — US",
    researchAdidasWomenShoesSource: "Women's shoes — US",
    researchAdidasWomenDressSource: "Women's dresses and skirts — US",
    researchAdidasHubSource: "Size chart hub — US",
    researchZaraThSource: "What's My Size — Thailand",
    researchZaraMySizeSource: "What's My Size — official",
    researchZaraDressGarmentSource: "Imported: dress (flat garment cm)",
    researchZaraTopsGarmentSource: "Imported: women's top (flat garment cm)",
    researchZaraPantsGarmentSource: "Imported: women's trousers (flat garment cm)",
    researchZaraMenTopsGarmentSource: "Imported: men's top (flat garment cm)",
    researchZaraMenPantsGarmentSource: "Imported: men's trousers (flat garment cm)",
    researchZaraWomenShoesGarmentSource: "Imported: women's shoes (usable length cm)",
    researchZaraMenShoesGarmentSource: "Imported: men's shoes (usable length cm)",
    researchCosJpApparelSource: "Apparel size guide (cm) — Japan",
    researchCosThShoesSource: "Women's footwear (cm) — Thailand",
    researchCosAeMenShoesSource: "Men's footwear (cm) — UAE",
    researchCosUsSource: "Size guide — US",
    researchMujiMenSource: "Men's body chart — Japan FAQ",
    researchMujiWomenSource: "Women's body chart — Japan FAQ",
    researchGuMenSource: "Men's body chart — Japan",
    researchGuWomenSource: "Women's body chart — Japan",
    researchGuPantsSource: "Men's pants waist ranges revised in 2026",
    researchGapUkSource: "Size guide — UK (centimetre columns)",
    researchDecathlonSource: "Size guide — US (apparel in inches, shoes in cm)",
    researchLacosteSource: "Size guide — US (centimetre rows)",
    researchLevisUsSource: "Apparel size chart — US",
    researchLevisHelpSource: "Product size guide — Levi's Help",
    researchHmWomenSource: "Women's size guide — H&M Indonesia",
    researchHmMenSource: "Men's size guide — H&M UAE",
    researchHmUsSource: "Size guide hub — US",
    researchPumaAuSource: "Apparel body measurements — Australia",
    researchPumaUsShoesSource: "Footwear size guide — US",
    researchPumaEuShoesSource: "Footwear size charts — EU",
    researchNikeWomenTopsSource: "Women's tops — US",
    researchNikeMenTopsSource: "Men's tops — US",
    researchNikeMenPantsSource: "Men's pants — US",
    researchNikeWomenPantsSource: "Women's pants — US",
    researchNikeWomenDressSource: "Women's dresses — US",
    researchNikeMenShoesSource: "Men's footwear — US",
    researchNikeWomenShoesSource: "Women's footwear — US",
    researchUniqloThFaqSource: "How to read size charts — Thailand",
    researchUniqloUsFaqSource: "How to choose a size — US",
    researchUniqloMeasurementSource: "Length guide by height — Thailand",
    researchUniqloThMenChartSource: "Men's size chart — Thailand",
    researchUniqloThWomenChartSource: "Women's size chart — Thailand",
    researchUniqloJpMenDimensionSource: "Nude body dimensions — Japan",
    researchUniqloJpWomenDimensionSource: "Nude body dimensions — Japan",
    researchUniqloJpShoeSizeSource: "Footwear chart (対応サイズ cm) — Japan",
    appDataStatusLabel: "Data currently in the app",
    appChartVerified: "Verified chart available",
    appChartSample: "Sample data · not used for recommendations",
    appChartMissing: "No verified chart yet",
    partialSampleNote: "Other categories still use sample data and are not based on the links above.",
    viewSourceChart: "View source chart",
    sourceLinkDisclaimer: "Only verified charts drive recommendations — other links are brand reference pages.",
    footerText: "SizeMate · Find a fit that feels right",
    footerAuthor: "Original code by Kitipong Janpeng",
    footerTemplate: "Template",
    brandLogoDisclaimer: "Brand logos and trademarks belong to their owners and are shown for identification only; no endorsement is implied.",
    converterHeading: "Convert shoe sizes",
    converterIntro: "Choose the source region and size. The equivalents appear on the card below.",
    convertRegionLabel: "Source region",
    convertSizeLabel: "Starting size",
    convertPrivacy: "This comparison uses a general standard. A brand's own chart may differ.",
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
    measurementTypeBody: "Body measurements chart",
    measurementTypeGarment: "Flat garment chart — compares to garment dimensions, not body directly",
    sampleWarning: "This is sample data for trying the app, not a brand-verified size chart.",
    noGoodFit: "No close size match was found.",
    easeNotStatedWorn: (brand, size) => `${brand} ${size} is a garment measurement and the source does not state ease, so body size is not estimated and it is not compared with other brands.`,
    easeNotStatedTarget: brand => `${brand}'s chart is a garment measurement and the source does not state ease, so body size is not estimated.`,
    publishedSizeColumn: "Size",
    publishedRangeHeading: "Published range (cm)",
    pointedSize: size => `Row matching the entered numbers: ${size}`,
    thisRow: "This row",
    moreMeasures: "Still blank on this row",
    edgeBelow: (label, cm) => `${label} is ${cm} cm under the lower edge`,
    edgeAbove: (label, cm) => `${label} is ${cm} cm over the upper edge`,
    edgeExact: label => `${label} matches the printed value`,
    edgeOnLow: label => `${label} is on the lower edge of the range`,
    edgeOnHigh: label => `${label} is on the upper edge of the range`,
    edgeInside: (label, low, high) => `${label} is inside the range, ${low} cm from the lower edge and ${high} cm from the upper edge`,
    edgeEaseBasis: cm => `Distance is measured after adding the ${cm} cm ease the source states`,
    edgeFitBasis: cm => `The fit preference shifts the number by ${cm} cm`,
    betweenSizes: (first, second) => `Between sizes ${first} and ${second}.`,
    errorHeading: "Could not recommend a size",
    errorBrandNotFound: "The selected brand was not found.",
    errorChartNotFound: "No verified size chart was found for this brand and category.",
    errorKnownChart: "The brand you already wear has no chart for this category.",
    errorKnownSize: "That size is not on the chart for the brand you already wear.",
    errorFootLength: "Foot length must be between 10 and 40 centimeters.",
    errorHeight: "Height must be between 50 and 250 centimeters.",
    errorSizeRange: "That size is out of range. Check the region and unit (KR and CN use mm).",
    errorBodyRange: "Chest, waist and hip must be between 40 and 200 cm.",
    errorPositive: "Measurements must be numbers above 0.",
    errorNumeric: "Enter a number for the size.",
    insufficientMeasurements: "Too few measurements match this chart. Add measurements from the guide or try a brand with a more detailed chart.",
    outsideChart: "No close size in this chart. Check the measurement units or try another brand.",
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
const unitField = document.querySelector("#unit-field");
const brandField = document.querySelector("#brand-field");
const convertFields = document.querySelector("#convert-fields");
const convertRegionField = document.querySelector("#convert-region-field");
const submitLabel = document.querySelector("#submit-label");
const formNote = document.querySelector("#form-note");
let lastConversionMeta = null;
let selectedUnit = unit.value;
let language = localStorage.getItem("sizemate-language") === "en" ? "en" : "th";
let converterMode = false;
let lastRecommendation = null;
let recommendationVersion = 0;
let refreshInPlace = false;

function invalidateRecommendation() {
  recommendationVersion++;
  lastRecommendation = null;
  if (!converterMode) showEmptyResult();
}

const recommendationForm = document.querySelector("#recommend-form");
recommendationForm.addEventListener("input", invalidateRecommendation);

let lastConversion = null;
let converterFootLength = "25";

const unitLabels = {cm: "cm", inch: "in", mm: "mm"};

const MEASURE_GUIDE_STEP_KEYS = {
  body_standard: ["guideBodyStandard1", "guideBodyStandard2", "guideBodyStandard3"],
  body_nike_women: ["guideBodyNikeWomen1", "guideBodyNikeWomen2", "guideBodyNikeWomen3"],
  body_nike_men_tops: ["guideBodyNikeMen1", "guideBodyNikeMen2", "guideBodyStandard3"],
  body_adidas: ["guideBodyAdidas1", "guideBodyStandard2", "guideBodyStandard3"],
  body_uniqlo: ["guideBodyUniqlo1", "guideBodyUniqlo2", "guideBodyStandard3"],
  body_levis_pants: ["guideBodyLevis1", "guideBodyLevis2", "guideBodyStandard3"],
  body_hm: ["guideBodyHm1", "guideBodyStandard2", "guideBodyStandard3"],
  body_cos: ["guideBodyCos1", "guideBodyStandard2", "guideBodyStandard3"],
  body_zara_fallback: ["guideBodyZaraFallback1", "guideBodyStandard2"],
  body_asics_women: ["guideBodyAsicsWomen1", "guideBodyNikeWomen2", "guideBodyStandard3"],
  body_puma: ["guideBodyPuma1", "guideBodyStandard2", "guideBodyStandard3"],
  garment_zara: ["guideGarmentZara1", "guideGarmentZara2", "guideGarmentZara3"],
  garment_zara_flat: ["guideGarmentZaraFlat1", "guideGarmentZaraFlat2"],
  foot_standard: ["guideFootStandard1", "guideFootStandard2", "guideFootStandard3"],
  foot_garment_product: ["guideFootGarment1", "guideFootStandard2"],
  foot_nike: ["guideFootNike1", "guideFootStandard2"],
  foot_adidas: ["guideFootAdidas1", "guideFootStandard2"],
  foot_new_balance: ["guideFootNewBalance1", "guideFootStandard2"],
  foot_asics: ["guideFootAsics1", "guideFootStandard2"],
  foot_zara: ["guideFootZara1", "guideFootZara2"],
  foot_zara_product: ["guideFootZaraProduct1", "guideFootZara2"],
};

const DEFAULT_FIELD_LABEL_KEYS = {
  height: "heightLabel",
  chest: "chestLabel",
  waist: "waistLabel",
  hip: "hipLabel",
  foot_length: "footLengthLabel",
};

const CATEGORY_MEASURES = {
  tops: ["height", "chest", "waist"],
  pants: ["height", "waist", "hip"],
  dress: ["chest", "waist", "hip"],
  shoes: ["foot_length"],
};

let lastMeasurementGuide = null;

const MEASURE_GUIDE_FIGURES = {
  body: {src: "/static/measure-guides/body-measures-cc.svg", altKey: "guideFigureBody"},
  garment_flat: {src: "/static/measure-guides/garment-flat.svg", altKey: "guideFigureGarment"},
  foot: {src: "/static/measure-guides/foot-mondopoint.svg", altKey: "guideFigureFoot"},
  shoe_insole: {src: "/static/measure-guides/shoesize-chart-en.svg", altKey: "guideFigureShoeInsole"},
};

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
  document.querySelectorAll("[data-i18n-placeholder]").forEach(element => {
    element.setAttribute("placeholder", t(element.dataset.i18nPlaceholder));
  });
  document.querySelectorAll("[data-language]").forEach(button => {
    const active = button.dataset.language === language;
    button.setAttribute("aria-pressed", String(active));
  });

  applyMeasurementFieldLabels(lastMeasurementGuide?.field_labels || {});
  if (lastMeasurementGuide) {
    updateMeasurementInputLabels(lastMeasurementGuide.category === "shoes");
    renderGuidePanel("measure-guide", lastMeasurementGuide);
    renderGuidePanel("foot-measure-guide", lastMeasurementGuide);
  }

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

function applyMeasurementFieldLabels(overrides) {
  document.querySelectorAll("[data-field-label]").forEach(span => {
    const field = span.dataset.fieldLabel;
    const key = overrides[field] || DEFAULT_FIELD_LABEL_KEYS[field];
    if (key) span.textContent = t(key);
  });
}

function measurementInputRoot() {
  if (!shoeFields?.hidden) return shoeFields;
  return bodyFields;
}

function getActiveMeasurementInput() {
  return measurementInputRoot()?.querySelector('input[name="measurement_input"]:checked')?.value || "body";
}

function resolveGuideStepId(guide) {
  if (guide.measurement_type === "garment" && getActiveMeasurementInput() === "garment_flat") {
    if (guide.category === "shoes") return "foot_zara_product";
    return "garment_zara_flat";
  }
  return guide.guide_id;
}

function updateMeasurementInputLabels(isShoes) {
  const bodyKey = isShoes ? "measurementInputBodyShoe" : "measurementInputBody";
  const garmentKey = isShoes ? "measurementInputGarmentShoe" : "measurementInputGarment";
  document.querySelectorAll(".measurement-input-body-label").forEach(el => {
    el.textContent = t(bodyKey);
  });
  document.querySelectorAll(".measurement-input-garment-label").forEach(el => {
    el.textContent = t(garmentKey);
  });
}

function syncMeasurementInputField(guide) {
  const bodyField = document.getElementById("body-measurement-input-field");
  const footField = document.getElementById("foot-measurement-input-field");
  const isShoes = guide?.category === "shoes";
  const show = Boolean(guide?.allows_garment_input);
  if (bodyField) bodyField.hidden = isShoes || !show;
  if (footField) footField.hidden = !isShoes || !show;
  if (show) {
    updateMeasurementInputLabels(isShoes);
  } else if (!isShoes && bodyField) {
    const bodyRadio = bodyField.querySelector('input[value="body"]');
    if (bodyRadio) bodyRadio.checked = true;
  }
}

function summaryElementId(prefix) {
  return prefix === "foot-measure-guide" ? "foot-measure-guide-toggle-summary" : "measure-guide-toggle-summary";
}

function updateMeasureHint(prefix, guide) {
  const summary = document.getElementById(summaryElementId(prefix));
  if (!summary) return;
  const isFootPanel = prefix === "foot-measure-guide";
  if (converterMode || (isFootPanel && guide.category !== "shoes") || (!isFootPanel && guide.category === "shoes")) {
    return;
  }
  let text = "";
  if (guide.category === "shoes" && guide.brand === "Zara") {
    text = t("matchNoteFootZara");
  } else if (getActiveMeasurementInput() === "garment_flat") {
    text = t("matchNoteGarmentFlat");
  } else if (guide.match_note_key) {
    text = t(guide.match_note_key);
  }
  if (guide.chart_available === false) {
    text = `${t("measureHintNoChart")} ${text}`.trim();
  }
  if (guide.category === "shoes" && !text) {
    text = t("matchNoteFoot");
  }
  if (!text) {
    text = guide.category === "shoes" ? t("measureGuideIntroCollapsedFoot") : t("measureGuideIntroCollapsed");
  }
  summary.textContent = text;
}

function selectedBrandName() {
  const option = brandSelect?.selectedOptions?.[0];
  if (!option) return "";
  return option.textContent.split("·")[0].trim();
}

function buildFallbackGuide(category, gender) {
  const brand = selectedBrandName();
  const isShoes = category === "shoes";
  let guide_id = isShoes ? "foot_standard" : "body_standard";
  if (!isShoes && brand === "Zara") guide_id = "body_zara_fallback";
  if (isShoes && brand === "Zara") guide_id = "foot_zara";
  return {
    brand,
    category,
    gender,
    guide_id,
    measurement_type: isShoes && brand === "Zara" ? "garment" : "body",
    field_labels: {},
    match_note_key: isShoes ? "matchNoteFoot" : "matchNoteBody",
    chart_available: false,
    source_url: null,
    how_to_measure_url: null,
    allows_garment_input: isShoes && brand === "Zara",
  };
}

function updateGuideFigure(prefix, guide) {
  const img = document.getElementById(`${prefix}-figure`);
  if (!img) return;
  let kind = "body";
  if (guide.category === "shoes") {
    kind =
      guide.measurement_type === "garment" && getActiveMeasurementInput() === "garment_flat"
        ? "shoe_insole"
        : "foot";
  } else if (guide.measurement_type === "garment" && getActiveMeasurementInput() === "garment_flat") {
    kind = "garment_flat";
  }
  const meta = MEASURE_GUIDE_FIGURES[kind];
  img.src = meta.src;
  img.alt = t(meta.altKey);
}

function bindGuideLink(element, url, labelKey) {
  if (!element) return;
  if (url) {
    element.href = url;
    element.textContent = t(labelKey);
    element.hidden = false;
  } else {
    element.hidden = true;
  }
}

function renderGuidePanel(prefix, guide) {
  const stepsEl = document.getElementById(`${prefix}-steps`);
  const kindEl = document.getElementById(`${prefix}-kind`);
  const sourceEl = document.getElementById(`${prefix}-source`);
  const helpEl = document.getElementById(`${prefix}-help`);
  if (!stepsEl) return;

  const isFootPanel = prefix === "foot-measure-guide";
  if ((isFootPanel && guide.category !== "shoes") || (!isFootPanel && guide.category === "shoes")) {
    return;
  }

  const stepKeys =
    MEASURE_GUIDE_STEP_KEYS[resolveGuideStepId(guide)] ||
    (guide.category === "shoes" ? MEASURE_GUIDE_STEP_KEYS.foot_standard : MEASURE_GUIDE_STEP_KEYS.body_standard);
  stepsEl.innerHTML = stepKeys.map(key => `<li>${escapeHtml(t(key))}</li>`).join("");

  if (kindEl) {
    if (guide.category === "shoes") {
      kindEl.hidden = false;
      kindEl.textContent =
        getActiveMeasurementInput() === "garment_flat"
          ? t("guideKindGarment")
          : t("guideKindFoot");
    } else {
      kindEl.hidden = false;
      kindEl.textContent =
        guide.measurement_type === "garment" ? t("guideKindGarment") : t("guideKindBody");
    }
  }

  bindGuideLink(helpEl, guide.how_to_measure_url, "guideBrandMeasureLink");
  bindGuideLink(sourceEl, guide.source_url, "guideOfficialChartLink");

  updateGuideFigure(prefix, guide);
  updateMeasureHint(prefix, guide);
}

let guideVersion = 0;
async function refreshMeasurementGuide() {
  const version = ++guideVersion;
  if (converterMode || !brandSelect?.value) return;
  const brandId = Number(brandSelect.value);
  const gender = document.querySelector("#gender").value;
  const isShoes = categoryInput.value === "shoes";
  const category = isShoes ? "shoes" : document.querySelector("#clothing-category").value;
  const params = new URLSearchParams({category, gender});
  try {
    const response = await fetch(`/api/v1/brands/${brandId}/measurement-guide?${params}`);
    if (!response.ok) throw new Error("Guide unavailable");
    const guide = await response.json();
    if (version !== guideVersion) return;
    lastMeasurementGuide = guide;
    if (lastMeasurementGuide.chart_available === undefined) {
      lastMeasurementGuide.chart_available = true;
    }
    syncMeasurementInputField(lastMeasurementGuide);
    applyMeasurementFieldLabels(lastMeasurementGuide.field_labels || {});
    renderGuidePanel("measure-guide", lastMeasurementGuide);
    renderGuidePanel("foot-measure-guide", lastMeasurementGuide);
  } catch {
    if (version !== guideVersion) return;
    lastMeasurementGuide = buildFallbackGuide(category, gender);
    syncMeasurementInputField(lastMeasurementGuide);
    applyMeasurementFieldLabels({});
    renderGuidePanel("measure-guide", lastMeasurementGuide);
    renderGuidePanel("foot-measure-guide", lastMeasurementGuide);
  }
}

const compareInputs = [...document.querySelectorAll('input[name="compare_brand"]')];
function syncComparison() {
  for (const input of compareInputs) {
    input.disabled = input.value === brandSelect.value;
    input.closest("label").hidden = input.disabled;
    if (input.disabled) input.checked = false;
  }
  const count = compareInputs.filter(input => input.checked).length;
  document.querySelector("#compare-count").textContent = count ? "+" + count : "";
}
document.querySelector("#compare-brands").addEventListener("change", syncComparison);
for (const id of ["compare-all", "compare-clear"]) {
  document.getElementById(id).addEventListener("click", () => {
    invalidateRecommendation();
    for (const input of compareInputs) input.checked = id === "compare-all";
    syncComparison();
  });
}
syncComparison();
brandSelect.addEventListener("change", () => {
  syncComparison();
  updateSelectedBrandLogo();
  refreshMeasurementGuide();
});
document.querySelector("#gender").addEventListener("change", () => {
  refreshMeasurementGuide();
  refreshKnownSizes();
});
document.querySelector("#clothing-category").addEventListener("change", () => {
  refreshMeasurementGuide();
  refreshKnownSizes();
});
document.querySelectorAll('input[name="sizing_mode"]').forEach(input => {
  input.addEventListener("change", () => {
    setCategory(document.querySelector("[data-category].active")?.dataset.category || "clothing");
  });
});
document.querySelector("#known-brand")?.addEventListener("change", refreshKnownSizes);
function bindMeasurementInputRadios() {
  [bodyFields, shoeFields].forEach(root => {
    root?.querySelectorAll('input[name="measurement_input"]').forEach(input => {
      if (input.dataset.measureInputBound) return;
      input.dataset.measureInputBound = "true";
      input.addEventListener("change", () => {
        if (lastMeasurementGuide) {
          renderGuidePanel("measure-guide", lastMeasurementGuide);
          renderGuidePanel("foot-measure-guide", lastMeasurementGuide);
        }
      });
    });
  });
}
bindMeasurementInputRadios();

function sizingMode() {
  return document.querySelector('input[name="sizing_mode"]:checked')?.value || "measure";
}

function currentCategory() {
  return categoryInput.value === "shoes" ? "shoes" : document.querySelector("#clothing-category").value;
}

let knownSizeVersion = 0;
async function refreshKnownSizes() {
  const version = ++knownSizeVersion;
  const sizeSelect = document.querySelector("#known-size");
  const knownBrand = document.querySelector("#known-brand");
  if (!sizeSelect || !knownBrand?.value || sizingMode() !== "known" || converterMode) return;
  const previous = sizeSelect.value;
  sizeSelect.innerHTML = "";
  const params = new URLSearchParams({
    category: currentCategory(),
    gender: document.querySelector("#gender").value,
  });
  try {
    const response = await fetch(`/api/v1/brands/${knownBrand.value}/sizes?${params}`);
    const body = response.ok ? await response.json() : {sizes: []};
    if (version !== knownSizeVersion) return;
    const sizes = body.sizes || [];
    if (!sizes.length) {
      sizeSelect.innerHTML = `<option value="">${escapeHtml(t("knownSizeEmpty"))}</option>`;
      return;
    }
    sizeSelect.innerHTML = sizes
      .map(label => `<option value="${escapeHtml(label)}">${escapeHtml(label)}</option>`)
      .join("");
    if (sizes.includes(previous)) sizeSelect.value = previous;
  } catch {
    if (version !== knownSizeVersion) return;
    sizeSelect.innerHTML = `<option value="">${escapeHtml(t("knownSizeEmpty"))}</option>`;
  }
}

function syncSizingMode() {
  const known = sizingMode() === "known" && !converterMode;
  const knownFields = document.querySelector("#known-fit-fields");
  const modeField = document.querySelector("#sizing-mode-field");
  const brandLabel = document.querySelector("#brand-field-label");
  if (modeField) modeField.hidden = converterMode;
  if (knownFields) knownFields.hidden = !known;
  if (brandLabel) brandLabel.textContent = t("brandLabel");
  const ocrRead = document.querySelector("#ocr-read");
  if (ocrRead) ocrRead.hidden = converterMode || known;
  if (known) {
    bodyFields.hidden = true;
    shoeFields.hidden = true;
    unitField.hidden = true;
    refreshKnownSizes();
  }
}

function setCategory(category) {
  invalidateRecommendation();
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
  unitField.hidden = isConvert;
  convertRegionField.hidden = !isConvert;
  brandField.hidden = isConvert;
  convertFields.hidden = !isConvert;
  const ocrRead = document.querySelector("#ocr-read");
  if (ocrRead) ocrRead.hidden = isConvert || sizingMode() === "known";
  formCard.hidden = false;
  submitLabel.dataset.i18n = isConvert ? "convertButton" : "recommendButton";
  submitLabel.textContent = t(submitLabel.dataset.i18n);
  formNote.dataset.i18n = isConvert ? "convertPrivacy" : "measurementPrivacy";
  formNote.textContent = t(formNote.dataset.i18n);
  resultCard.classList.remove("hidden");
  if (isConvert) {
    showConverter();
  } else if (lastRecommendation) {
    renderResult(lastRecommendation, false);
  } else {
    showEmptyResult();
  }
  syncSizingMode();
  for (const panel of [bodyFields, shoeFields, convertFields]) {
    panel.querySelectorAll('input[type="number"]').forEach(input => {
      input.disabled = panel.hidden;
    });
  }
  refreshMeasurementGuide();
}

tabs.forEach(tab => tab.addEventListener("click", () => setCategory(tab.dataset.category)));
document.querySelector("#clothing-category").addEventListener("change", event => {
  if (categoryInput.value !== "shoes") categoryInput.value = event.target.value;
});

// Each region counts in its own unit, so a number cannot carry over between them.
const CONVERT_DEFAULT_SIZES = {US: "9", UK: "8", EU: "40", JP: "25", KR: "250", CN: "250"};
document.querySelector("#convert-region").addEventListener("change", event => {
  document.querySelector("#convert-size").value = CONVERT_DEFAULT_SIZES[event.target.value];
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

document.querySelector("#ocr-file")?.addEventListener("change", async event => {
  const file = event.target.files?.[0];
  const status = document.querySelector("#ocr-status");
  if (!file || !status) return;
  status.hidden = false;
  status.textContent = t("ocrReading");
  const body = new FormData();
  body.append("file", file);
  try {
    const response = await fetch("/api/v1/ocr/measurements", {method: "POST", body});
    const result = await response.json().catch(() => ({}));
    if (!response.ok) {
      const errors = {
        "Image must be 4 MB or smaller": "ocrTooBig",
        "Too many image reads": "ocrBusy",
        "Could not read image": "ocrBadImage",
        "Measurement reader is not installed": "ocrMissing",
      };
      status.textContent = t(errors[result.detail] || "ocrBadImage");
      return;
    }
    const active = currentCategory() === "shoes" ? ["foot_length"] : ["height", "chest", "waist", "hip"];
    unit.value = "cm";
    unit.dispatchEvent(new Event("change"));
    for (const key of active) {
      const input = document.querySelector(`[data-measure="${key}"]`);
      if (input) input.value = "";
    }
    const used = [];
    for (const key of active) {
      const value = result.measurements_cm?.[key];
      if (value == null) continue;
      const input = document.querySelector(`[data-measure="${key}"]`);
      if (!input) continue;
      input.value = value;
      used.push(`${t(DEFAULT_FIELD_LABEL_KEYS[key])} ${value} cm`);
    }
    const ambiguous = (result.ambiguous || [])
      .filter(key => active.includes(key))
      .map(key => t(DEFAULT_FIELD_LABEL_KEYS[key]));
    const parts = [used.length ? t("ocrUsed", used.join(", ")) : t("ocrNone")];
    if (ambiguous.length) parts.push(t("ocrAmbiguous", ambiguous.join(", ")));
    status.textContent = parts.join(" ");
    if (used.length) document.querySelector("#recommend-form").requestSubmit();
  } catch {
    status.textContent = t("ocrBadImage");
  }
});

document.querySelector("#recommend-form").addEventListener("submit", async event => {
  event.preventDefault();
  const form = event.currentTarget;
  const submit = form.querySelector("[type=submit]");
  if (converterMode) {
    await submitConversion(submit);
    return;
  }
  const version = ++recommendationVersion;
  const inPlace = refreshInPlace;
  refreshInPlace = false;
  const data = new FormData(form);
  const measurements = {};
  const fields = currentCategory() === "shoes" ? ["foot_length"] : ["height", "chest", "waist", "hip"];
  for (const key of fields) {
    const value = data.get(key);
    if (value !== null && value !== "") {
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
    measurement_input: getActiveMeasurementInput(),
  };
  if (sizingMode() === "known") {
    payload.measurements = {};
    payload.measurement_input = "body";
    payload.known_fit = {
      brand_id: Number(document.querySelector("#known-brand").value),
      size_label: document.querySelector("#known-size").value,
    };
  }
  submit.disabled = true;
  submit.setAttribute("aria-busy", "true");
  resultCard.classList.remove("hidden");
  if (!inPlace) {
    document.querySelector("#result-content").innerHTML = `<div class="empty"><div class="empty-icon"><i class="ti ti-loader-2"></i></div><p class="empty-title">${escapeHtml(t("resultPending"))}</p></div>`;
  }
  try {
    const targets = [
      compareInputs.find(input => input.value === String(payload.brand_id)),
      ...compareInputs.filter(input => input.checked),
    ];
    if (!targets[0]) {
      renderResult({error: "Brand not found"});
      return;
    }
    const results = [];
    // Bound simultaneous requests when comparing the entire catalog.
    for (let i = 0; i < targets.length; i += 4) {
      if (version !== recommendationVersion) return;
      const batch = targets.slice(i, i + 4);
      results.push(...await Promise.all(batch.map(async input => {
        const brand = input.dataset.name;
        try {
          const response = await fetch("/api/v1/recommend", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({...payload, brand_id: Number(input.value)}),
            signal: AbortSignal.timeout(15000),
          });
          const result = await response.json();
          return response.ok ? result : {brand, error: result.detail || "compareFailed"};
        } catch {
          return {brand, error: "compareFailed"};
        }
      })));
    }
    if (version !== recommendationVersion) return;
    const selected = Math.max(0, results.findIndex(item => !item.error && !item.no_match_reason));
    lastRecommendation = results.length === 1 ? results[0] : {results, selected};
    if (!converterMode) renderResult(lastRecommendation, !inPlace);
  } finally {
    submit.disabled = false;
    submit.removeAttribute("aria-busy");
  }
});

function showEmptyResult() {
  resultTitle.textContent = t("resultHeading");
  resultCard.classList.remove("hidden");
  document.querySelector("#result-content").innerHTML = `<div class="empty"><div class="empty-icon"><i class="ti ti-ruler-measure"></i></div><p class="empty-title">${escapeHtml(t("resultEmpty"))}</p></div>`;
}

function localizedError(error) {
  const errorKeys = {
    compareFailed: "compareFailed",
    "Garment measurements are only supported for garment charts": "compareBody",
    "known_fit requires brand_id and size_label": "errorKnownSize",
    "Brand not found": "errorBrandNotFound",
    "Verified chart not found": "errorChartNotFound",
    "Known chart not found": "errorKnownChart",
    "Known size not found": "errorKnownSize",
    "Foot length must be between 10 and 40 cm": "errorFootLength",
    "Height must be between 50 and 250 cm": "errorHeight",
    "Size must be numeric": "errorNumeric",
    "Size is out of range": "errorSizeRange",
    "Chest, waist and hip must be between 40 and 200 cm": "errorBodyRange",
    "Measurements must be positive finite numbers": "errorPositive",
    "Measurement out of range": "errorPositive",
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

function recommendationNote(result) {
  if (result.note_key === "easeNotStated") {
    return result.published_from === "worn"
      ? t("easeNotStatedWorn", result.known_fit.brand, result.known_fit.size)
      : t("easeNotStatedTarget", result.brand);
  }
  let note = result.note ? localizedNote(result.note) : "";
  if (result.no_match_reason === "insufficient_measurements") note = t("insufficientMeasurements");
  if (result.no_match_reason === "outside_chart") note = t("outsideChart");
  const model = result.chart_source?.model;
  return model ? [t("modelOnly") + " " + model, note].filter(Boolean).join(" · ") : note;
}

function renderResult(result, shouldScroll = true) {
  if (result.results) {
    renderResult(result.results[result.selected], false);
    resultTitle.textContent = t("compareTitle");
    const list = document.createElement("div");
    list.className = "list-group mb-3";
    list.id = "comparison-results";
    result.results.forEach((item, index) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "list-group-item list-group-item-action text-start";
      button.setAttribute("aria-pressed", String(index === result.selected));
      button.classList.toggle("active", index === result.selected);
      const best = item.recommendations?.[0];
      const summary = best && best.size !== "Unknown" ? best.size : t("sizeUnavailable");
      button.innerHTML = `<span class="d-flex justify-content-between gap-2"><strong>${escapeHtml(item.brand)}</strong><span>${escapeHtml(summary)}</span></span>`;
      if (item.error || item.note || item.chart_source?.model) {
        const note = document.createElement("small");
        note.textContent = item.error ? localizedError(item.error) : recommendationNote(item);
        button.append(note);
      }
      button.addEventListener("click", () => {
        result.selected = index;
        renderResult(result, false);
        const updated = document.querySelector("#comparison-results");
        updated.querySelector("[aria-pressed=true]").focus({preventScroll: true});
        updated.nextElementSibling?.scrollIntoView({block: "nearest"});
      });
      list.append(button);
    });
    const hint = document.createElement("p");
    hint.className = "text-secondary small mb-2";
    hint.textContent = t("compareHint");
    document.querySelector("#result-content").prepend(hint, list);
    const active = list.children[result.selected];
    list.scrollTop = active.offsetTop - list.firstElementChild.offsetTop - list.clientHeight / 3;
    if (shouldScroll) resultCard.scrollIntoView({behavior: "smooth", block: "start"});
    return;
  }
  const content = document.querySelector("#result-content");
  resultTitle.textContent = t("resultHeading");
  resultCard.classList.remove("hidden");
  if (result.error) {
    content.innerHTML = `<div class="alert alert-danger mb-0"><h2 class="h3">${escapeHtml(t("errorHeading"))}</h2><p class="mb-0">${escapeHtml(localizedError(result.error))}</p></div>`;
    return;
  }
  const best = result.recommendations[0];
  const bestSize = !best || best.size === "Unknown" ? t("sizeUnavailable") : best.size;
  const pointed = Boolean(best && best.size !== "Unknown");
  const conversionLabels = {
    "US Men": t("usMen"),
    "US Women": t("usWomen"),
    "JP/CM": t("jpCm"),
    Mondopoint: t("mondopoint"),
  };
  const conversions = Object.entries(result.conversions || {}).map(([key, value]) =>
    `<div class="datagrid-item"><div class="datagrid-title">${escapeHtml(conversionLabels[key] || key)}</div><div class="datagrid-content">${escapeHtml(value)}</div></div>`
  ).join("");
  const sourceUrl = result.chart_source.url || "";
  const isSample = sourceUrl.includes("example.com");
  const sourceTypes = {
    official: t("sourceOfficial"),
    marketplace: t("sourceMarketplace"),
    user_submitted: t("sourceUser"),
  };
  const sourceType = isSample ? t("sourceSample") : (sourceTypes[result.chart_source.type] || t("sourceUnknown"));
  const measureType =
    result.chart_source.measurement_type === "garment"
      ? t("measurementTypeGarment")
      : t("measurementTypeBody");
  const inputSummary =
    result.chart_source.measurement_input === "garment_flat"
      ? t("resultInputGarmentFlat")
      : result.chart_source.ease_stated
        ? t("resultInputBody", result.chart_source.garment_ease_cm)
        : "";
  const effectiveDate = new Date(`${result.chart_source.updated}T00:00:00`);
  const updatedDate = Number.isNaN(effectiveDate.valueOf())
    ? result.chart_source.updated
    : effectiveDate.toLocaleDateString(language === "th" ? "th-TH" : "en-US", {day: "numeric", month: "short", year: "numeric"});
  const note = recommendationNote(result);
  const comparison = result.known_fit?.comparison || [];
  const formatCm = value => {
    const rounded = Math.round(Number(value) * 10) / 10;
    return Number.isInteger(rounded) ? String(rounded) : rounded.toFixed(1);
  };
  const formatRange = range => `${formatCm(range.min)}–${formatCm(range.max)}`;
  const measureOrder = ["height", "chest", "waist", "hip", "foot_length"];
  const measureKeys = [];
  for (const item of result.published_sizes || []) {
    const keys = Object.keys(item.measures);
    for (const key of [...measureOrder, ...keys]) {
      if (item.measures[key] && !measureKeys.includes(key)) measureKeys.push(key);
    }
  }
  const publishedRows = (result.published_sizes || []).map(item => {
    const marked = pointed && item.size === best.size;
    const badge = marked
      ? ` <span class="badge bg-primary-lt text-primary">${escapeHtml(t("thisRow"))}</span>`
      : "";
    const ranges = measureKeys.map(key => {
      const range = item.measures[key];
      return `<td class="text-end">${range ? escapeHtml(formatRange(range)) : "—"}</td>`;
    }).join("");
    return `<tr${marked ? ' class="table-active"' : ""}><th scope="row">${escapeHtml(item.size)}${badge}</th>${ranges}</tr>`;
  }).join("");
  const publishedHead = measureKeys.map(key =>
    `<th scope="col" class="text-end">${escapeHtml(t(DEFAULT_FIELD_LABEL_KEYS[key] || key))}</th>`
  ).join("");
  const publishedTable = publishedRows
    ? `<p class="text-secondary small mb-2">${escapeHtml(t("publishedRangeHeading"))}</p><div class="size-chart-scroll mb-3"><table class="table table-vcenter card-table size-chart"><thead><tr><th scope="col">${escapeHtml(t("publishedSizeColumn"))}</th>${publishedHead}</tr></thead><tbody>${publishedRows}</tbody></table></div>`
    : "";
  const edgeLine = edge => {
    const label = t(DEFAULT_FIELD_LABEL_KEYS[edge.key] || edge.key);
    if (edge.position === "below") return t("edgeBelow", label, formatCm(edge.cm));
    if (edge.position === "above") return t("edgeAbove", label, formatCm(edge.cm));
    if (edge.position === "exact") return t("edgeExact", label);
    if (edge.position === "on_low") return t("edgeOnLow", label);
    if (edge.position === "on_high") return t("edgeOnHigh", label);
    return t("edgeInside", label, formatCm(edge.from_low_cm), formatCm(edge.from_high_cm));
  };
  const edges = pointed ? (result.printed_edges || []) : [];
  const edgeItems = edges.map(edge => `<li>${escapeHtml(edgeLine(edge))}</li>`).join("");
  const easeCm = edges.find(edge => edge.ease_cm)?.ease_cm || 0;
  const fitCm = edges.find(edge => edge.fit_shift_cm)?.fit_shift_cm || 0;
  const basis = [easeCm ? t("edgeEaseBasis", formatCm(easeCm)) : "", fitCm ? t("edgeFitBasis", formatCm(fitCm)) : ""].filter(Boolean).join(" ");
  const edgeBlock = edgeItems
    ? `<ul class="mb-2">${edgeItems}</ul>${basis ? `<p class="text-secondary small mb-3">${escapeHtml(basis)}</p>` : ""}`
    : "";
  const pointer = pointed ? `<p class="mb-2">${escapeHtml(t("pointedSize", bestSize))}</p>` : "";
  const pointedRow = pointed
    ? (result.published_sizes || []).find(item => item.size === best.size)
    : null;
  const enteredKeys = new Set(edges.map(edge => edge.key));
  const moreKeys = pointedRow && !result.known_fit
    ? (CATEGORY_MEASURES[currentCategory()] || []).filter(key => pointedRow.measures[key] && !enteredKeys.has(key))
    : [];
  const moreFields = moreKeys.map(key => {
    const source = document.querySelector(`#recommend-form [data-measure="${key}"]`);
    if (source?.value) return "";
    const label = t(DEFAULT_FIELD_LABEL_KEYS[key] || key);
    const unitLabel = unitLabels[selectedUnit] || selectedUnit;
    const min = source?.min ? ` min="${escapeHtml(source.min)}"` : "";
    const max = source?.max ? ` max="${escapeHtml(source.max)}"` : "";
    const step = source?.step ? ` step="${escapeHtml(source.step)}"` : ` step="0.1"`;
    return `<div class="col-6"><label class="form-label" for="more-${escapeHtml(key)}">${escapeHtml(label)} <span class="text-secondary">(${escapeHtml(unitLabel)})</span></label><input class="form-control" id="more-${escapeHtml(key)}" data-more-measure="${escapeHtml(key)}" type="number" inputmode="decimal"${min}${max}${step}></div>`;
  }).join("");
  const moreBlock = moreFields
    ? `<div class="mt-1 mb-3"><p class="text-secondary small mb-2">${escapeHtml(t("moreMeasures"))}</p><div class="row g-2">${moreFields}</div></div>`
    : "";
  const comparisonRows = comparison.map(item => {
    const label = t(DEFAULT_FIELD_LABEL_KEYS[item.key] || item.key);
    return `<tr><th scope="row">${escapeHtml(label)}</th><td class="text-end">${escapeHtml(formatRange(item.worn))}</td><td class="text-end">${escapeHtml(formatRange(item.suggested))}</td></tr>`;
  }).join("");
  const comparisonTable = comparisonRows
    ? `<div class="size-chart-scroll mb-2"><table class="table table-vcenter card-table size-chart">
        <thead><tr><th></th><th class="text-end">${escapeHtml(result.known_fit.brand)} ${escapeHtml(result.known_fit.size)}</th><th class="text-end">${escapeHtml(result.brand)} ${escapeHtml(bestSize)}</th></tr></thead>
        <tbody>${comparisonRows}</tbody>
      </table></div><p class="text-secondary small mb-3">${escapeHtml(t("knownCompareCaption"))}</p>`
    : "";
  const brandInitial = escapeHtml(String(result.brand).trim().charAt(0).toUpperCase());
  const brandLogo = result.brand_logo_url
    ? `<span class="brand-logo-frame result-brand-logo" aria-hidden="true"><img class="brand-logo-image" src="${escapeHtml(result.brand_logo_url)}" alt=""><span class="brand-logo-fallback" hidden>${brandInitial}</span></span>`
    : `<span class="brand-logo-frame result-brand-logo" aria-hidden="true"><span class="brand-logo-fallback">${brandInitial}</span></span>`;

  content.innerHTML = `
    <div class="d-flex align-items-center gap-2 mb-3">${brandLogo}<div class="h3 mb-0">${escapeHtml(result.brand)}</div></div>
    ${result.known_fit ? `<div class="alert alert-primary mb-3">${escapeHtml(t("knownFitResult", result.known_fit.brand, result.known_fit.size))}</div>` : ""}
    ${comparisonTable}
    ${note ? `<div class="alert alert-info">${escapeHtml(note)}</div>` : ""}
    ${pointer}
    ${publishedTable}
    ${edgeBlock}
    ${moreBlock}
    ${isSample ? `<div class="alert alert-warning">${escapeHtml(t("sampleWarning"))}</div>` : ""}
    ${conversions ? `<h3 class="h4 mt-3">${escapeHtml(t("equivalentSizes"))}</h3><div class="datagrid">${conversions}</div>` : ""}
    <p class="text-secondary small mt-3 mb-0">${escapeHtml(t("sourceHeading"))}: ${escapeHtml(sourceType)} · ${escapeHtml(t("regionLabel"))} ${escapeHtml(result.chart_source.region)}<br>
      ${escapeHtml(measureType)}<br>
      ${inputSummary ? `${escapeHtml(inputSummary)}<br>` : ""}
      ${escapeHtml(t("effectiveDate"))} ${escapeHtml(updatedDate)}
      ${sourceUrl && !isSample ? `<br><a href="${escapeHtml(sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(t("openSource"))}</a>` : ""}</p>
  `;
  bindBrandLogoFallbacks(content);
  content.querySelectorAll(".size-chart-scroll").forEach(chartScroll => {
    const activeRow = chartScroll.querySelector("tr.table-active");
    if (activeRow) chartScroll.scrollTop = activeRow.offsetTop - chartScroll.clientHeight / 2;
  });
  content.querySelectorAll("[data-more-measure]").forEach(input => {
    input.addEventListener("keydown", event => {
      if (event.key === "Enter") {
        event.preventDefault();
        input.blur();
      }
    });
    input.addEventListener("change", () => {
      const target = document.querySelector(`#recommend-form [data-measure="${input.dataset.moreMeasure}"]`);
      if (!target || input.value === "") return;
      target.value = input.value;
      refreshInPlace = true;
      recommendationForm.requestSubmit();
    });
  });
  if (shouldScroll) resultCard.scrollIntoView({behavior: "smooth", block: "nearest"});
}

function showConverter() {
  converterMode = true;
  resultTitle.textContent = t("converterHeading");
  resultCard.classList.remove("hidden");
  if (lastConversion) {
    renderConversion(lastConversion);
    return;
  }
  document.querySelector("#result-content").innerHTML = `<div class="empty"><div class="empty-icon"><i class="ti ti-arrows-exchange"></i></div><p class="empty-title">${escapeHtml(t("converterIntro"))}</p></div>`;
}

async function submitConversion(submit) {
  const region = document.querySelector("#convert-region").value;
  const size = document.querySelector("#convert-size").value;
  const gender = document.querySelector("#gender").value;
  submit.disabled = true;
  submit.setAttribute("aria-busy", "true");
  resultTitle.textContent = t("converterHeading");
  document.querySelector("#result-content").innerHTML = `<div class="empty"><div class="empty-icon"><i class="ti ti-loader-2"></i></div><p class="empty-title">${escapeHtml(t("resultPending"))}</p></div>`;
  try {
    const response = await fetch(`/api/v1/convert?category=shoes&from=${encodeURIComponent(region)}&size=${encodeURIComponent(size)}&gender=${encodeURIComponent(gender)}`);
    const result = await response.json();
    if (!response.ok) {
      lastConversion = null;
      lastConversionMeta = null;
      document.querySelector("#result-content").innerHTML =
        `<div class="alert alert-danger mb-0">${escapeHtml(localizedError(result.detail))}</div>`;
      return;
    }
    lastConversion = result;
    lastConversionMeta = {region, size, gender};
    renderConversion(result);
  } catch {
    lastConversion = null;
    lastConversionMeta = null;
    document.querySelector("#result-content").innerHTML =
      `<div class="alert alert-danger mb-0">${escapeHtml(t("compareFailed"))}</div>`;
  } finally {
    submit.disabled = false;
    submit.removeAttribute("aria-busy");
  }
}

function renderConversion(result) {
  const conversionLabels = {
    "US Men": t("usMen"),
    "US Women": t("usWomen"),
    "JP/CM": t("jpCm"),
    Mondopoint: t("mondopoint"),
  };
  const meta = lastConversionMeta || {};
  const rows = Object.entries(result).map(([key, value]) =>
    `<div class="list-group-item d-flex align-items-center justify-content-between"><span class="text-secondary">${escapeHtml(conversionLabels[key] || key)}</span><strong>${escapeHtml(value)}</strong></div>`
  ).join("");
  resultTitle.textContent = t("converterHeading");
  document.querySelector("#result-content").innerHTML = `
    <div class="text-secondary">${escapeHtml(meta.region || "")}${meta.gender ? ` · ${escapeHtml(t(meta.gender))}` : ""}</div>
    <div class="display-4 mb-3">${escapeHtml(meta.size || "")}</div>
    <h3 class="h4">${escapeHtml(t("equivalentSizes"))}</h3>
    <div class="list-group list-group-flush">${rows}</div>
    <p class="text-secondary small mt-3 mb-0">${escapeHtml(t("conversionDisclaimer"))}</p>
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

function applyBrandSourceFilters() {
  const query = (document.querySelector("#brand-source-filter")?.value || "").trim().toLowerCase();
  const activeChip = document.querySelector("[data-source-filter].active");
  const statusFilter = activeChip?.dataset.sourceFilter || "all";

  document.querySelectorAll(".sources-brand-item").forEach(item => {
    const matchesQuery = !query || item.dataset.brandSource.includes(query);
    const hasImported = item.dataset.hasImported === "true";
    const matchesStatus =
      statusFilter === "all"
      || (statusFilter === "imported" && hasImported)
      || (statusFilter === "links" && !hasImported);
    item.classList.toggle("d-none", !(matchesQuery && matchesStatus));
  });
}

const brandSourceFilter = document.querySelector("#brand-source-filter");
if (brandSourceFilter) {
  brandSourceFilter.addEventListener("input", applyBrandSourceFilters);
}

document.querySelectorAll("[data-source-filter]").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll("[data-source-filter]").forEach(chip => {
      chip.classList.toggle("active", chip === button);
    });
    applyBrandSourceFilters();
  });
});

function initCollapsiblePanel(panelId, toggleId, storageKey, {defaultOpen = false} = {}) {
  const panel = document.getElementById(panelId);
  const toggle = document.getElementById(toggleId);
  if (!panel || !toggle) return;

  const syncToggle = () => {
    const open = panel.classList.contains("show");
    toggle.classList.toggle("collapsed", !open);
    toggle.setAttribute("aria-expanded", String(open));
  };

  const stored = storageKey ? localStorage.getItem(storageKey) : null;
  const shouldOpen = stored === "1" || (defaultOpen && stored !== "0");
  const Collapse = window.tabler?.bootstrap?.Collapse;
  if (shouldOpen && Collapse) {
    Collapse.getOrCreateInstance(panel, {toggle: false}).show();
  }
  syncToggle();

  panel.addEventListener("shown.bs.collapse", () => {
    if (storageKey) localStorage.setItem(storageKey, "1");
    syncToggle();
  });
  panel.addEventListener("hidden.bs.collapse", () => {
    if (storageKey) localStorage.setItem(storageKey, "0");
    syncToggle();
  });
}

function initMeasureGuidePanels() {
  initCollapsiblePanel("body-measure-guide-panel", "body-measure-guide-toggle", "sizemate.bodyMeasureGuideOpen", {
    defaultOpen: true,
  });
  initCollapsiblePanel("foot-measure-guide-panel", "foot-measure-guide-toggle", "sizemate.footMeasureGuideOpen", {
    defaultOpen: true,
  });
}

function initSourcesPanelCollapse() {
  initCollapsiblePanel("data-sources-panel", "data-sources-toggle", "sizemate.sourcesOpen");
}

bindBrandLogoFallbacks();
updateSelectedBrandLogo();
initMeasureGuidePanels();
initSourcesPanelCollapse();
applyLanguage();
refreshMeasurementGuide();
