# SizeMate — Handoff Document

> ระบบศูนย์รวมการเทียบไซซ์เสื้อผ้าและรองเท้า ใช้ได้ทุกแบรนด์และทุกภูมิภาค

| รายการ | รายละเอียด |
|---|---|
| **Project Name** | SizeMate |
| **Version** | v0.1 (Draft for Development) |
| **Prepared by** | SA/BA |
| **Tech Stack** | Python |
| **Status** | Ready for MVP Development |

---

## สารบัญ

1. [Background & Problem Statement](#1-background--problem-statement)
2. [Target Users (Personas)](#2-target-users-personas)
3. [Scope](#3-scope)
4. [User Stories & Acceptance Criteria](#4-user-stories--acceptance-criteria)
5. [User Flow](#5-user-flow)
6. [Data Model](#6-data-model)
7. [Size Recommendation Logic](#7-size-recommendation-logic)
8. [API Specification](#8-api-specification)
9. [Tech Stack](#9-tech-stack)
10. [Non-Functional Requirements](#10-non-functional-requirements)
11. [Risks & Mitigation](#11-risks--mitigation)
12. [ข้อเสนอแนะเพิ่มเติม](#12-ข้อเสนอแนะเพิ่มเติม)
13. [Milestones](#13-milestones)
14. [Open Questions](#14-open-questions)

---

## 1. Background & Problem Statement

### ปัญหาที่พบ (Pain Points)

- **ไซซ์แต่ละแบรนด์ไม่เท่ากัน:** M ของแบรนด์ A อาจเท่ากับ L ของแบรนด์ B
- **Size Chart ของแบรนด์เดียวกันยังไม่ตรงกัน:** แต่ละแหล่ง เช่น เว็บทางการ, Shopee, Lazada หรือ Amazon แสดงข้อมูลต่างกัน
- **ไซซ์แต่ละภูมิภาคต่างกัน:** US, UK, EU, JP, KR, CN และ Asia ใช้มาตรฐานต่างกัน และสรีระของคนแต่ละทวีปก็ต่างกันด้วย
- **ต้องหา Chart จากหลายที่:** เสียเวลาและสับสน ทำให้ซื้อผิดไซซ์และต้องเปลี่ยนหรือคืนสินค้า

### เป้าหมาย (Goals)

1. รวม Size Chart ของหลายแบรนด์ไว้ที่เดียว และ **ระบุแหล่งที่มาให้ตรวจสอบได้**
2. ให้ผู้ใช้กรอกสัดส่วนร่างกายครั้งเดียว แล้วระบบ **แนะนำไซซ์ที่เหมาะกับแต่ละแบรนด์**
3. แปลงไซซ์ข้ามภูมิภาคได้ (US ↔ UK ↔ EU ↔ JP ↔ TH)
4. ใช้งานง่าย ใช้บนมือถือได้ดี และได้ผลลัพธ์ภายในไม่เกิน 3 ขั้นตอน

### Success Metrics (KPI)

- ผู้ใช้ได้ไซซ์ที่แนะนำภายใน **60 วินาที**
- ความแม่นยำของการแนะนำ (Recommendation Accuracy) จาก Feedback ผู้ใช้ **≥ 80%**
- มีแบรนด์ในระบบ **≥ 30 แบรนด์** ภายในช่วง MVP

---

## 2. Target Users (Personas)

| Persona | ลักษณะ | ความต้องการ |
|---|---|---|
| **นักช้อปออนไลน์** | ซื้อเสื้อผ้าหรือรองเท้าออนไลน์บ่อย | รู้ไซซ์ที่ถูกต้องก่อนกดสั่ง |
| **ผู้ซื้อของต่างประเทศ** | สั่งจาก US, JP หรือ KR | แปลงไซซ์ข้ามภูมิภาค |
| **ผู้ซื้อให้คนอื่น** | ซื้อให้แฟน ลูก หรือพ่อแม่ | บันทึกได้หลายโปรไฟล์ |
| **Admin / Data Curator** | ผู้ดูแลระบบ | เพิ่มและแก้ไข Size Chart และตรวจสอบแหล่งที่มา |

---

## 3. Scope

### In Scope (MVP – Phase 1)

- กรอกสัดส่วนร่างกาย ได้แก่ เพศ ส่วนสูง น้ำหนัก รอบอก รอบเอว รอบสะโพก และความยาวเท้า
- เลือกแบรนด์และหมวดสินค้า แล้วได้ไซซ์ที่แนะนำ
- ตารางแปลงไซซ์ระหว่างภูมิภาคสำหรับเสื้อผ้าและรองเท้า
- ระบบ Admin สำหรับจัดการ Size Chart
- แปลงหน่วย cm ↔ inch
- คู่มือวิธีวัดตัวพร้อมรูปภาพประกอบ

### Phase 2

- ระบบสมาชิกที่บันทึกโปรไฟล์ได้หลายคน
- Feedback หลังซื้อ เช่น "ใส่พอดี / คับ / หลวม" เพื่อปรับความแม่นยำ
- เปรียบเทียบหลายแบรนด์พร้อมกัน
- Fit Preference แบบรัดรูป ปกติ หรือหลวม

### Phase 3 (Future)

- Browser Extension ที่แสดงไซซ์แนะนำทันทีเมื่อเปิดหน้าสินค้า
- รองรับ Size Chart ระดับรุ่นสินค้า (Product-level Size Chart)
- ประมาณสัดส่วนจากส่วนสูงและน้ำหนัก สำหรับคนที่ไม่มีสายวัด
- API สำหรับร้านค้าหรือพาร์ทเนอร์

### Out of Scope

- ไม่ขายสินค้าเอง (SizeMate ไม่ใช่ E-commerce)
- ยังไม่วัดตัวด้วยกล้อง AI หรือ Body Scan (พิจารณาภายหลัง)

---

## 4. User Stories & Acceptance Criteria

### US-01: กรอกสัดส่วนร่างกาย

> **ในฐานะ** ผู้ใช้ **ฉันต้องการ** กรอกสัดส่วนร่างกาย **เพื่อ** ให้ระบบแนะนำไซซ์ได้ถูกต้อง

**Acceptance Criteria**

- [ ] เลือกเพศได้ ได้แก่ ชาย หญิง หรือไม่ระบุ (Unisex) และเลือกกลุ่มอายุได้ ได้แก่ ผู้ใหญ่หรือเด็ก
- [ ] กรอกค่าได้ทั้ง cm และ inch โดยระบบแปลงหน่วยให้อัตโนมัติ
- [ ] ระบบตรวจค่าที่ไม่สมเหตุสมผล เช่น ส่วนสูงต้องอยู่ระหว่าง 50–250 cm
- [ ] ปล่อยฟิลด์ที่ไม่บังคับว่างได้ โดยระบบแจ้งว่าความแม่นยำจะลดลง
- [ ] มีปุ่ม "วิธีวัด" ที่แสดงภาพประกอบของแต่ละจุด

### US-02: แนะนำไซซ์เสื้อผ้าตามแบรนด์

> **ในฐานะ** ผู้ใช้ **ฉันต้องการ** เลือกแบรนด์และประเภทเสื้อผ้า **เพื่อ** รู้ว่าควรซื้อไซซ์อะไร

**Acceptance Criteria**

- [ ] ค้นหาแบรนด์ได้ด้วย Autocomplete
- [ ] เลือกหมวดได้ เช่น เสื้อยืด เชิ้ต กางเกง หรือแจ็กเก็ต
- [ ] แสดงไซซ์แนะนำพร้อม **Confidence Score (%)**
- [ ] ถ้าสัดส่วนอยู่ระหว่าง 2 ไซซ์ ให้แสดงทั้งสองไซซ์พร้อมคำอธิบาย เช่น "M พอดีตัว / L หลวมสบาย"
- [ ] แสดงแหล่งที่มาของ Size Chart และวันที่อัปเดตล่าสุด

### US-03: แนะนำไซซ์รองเท้า

> **ในฐานะ** ผู้ใช้ **ฉันต้องการ** กรอกความยาวเท้า **เพื่อ** รู้ไซซ์รองเท้าของแต่ละแบรนด์

**Acceptance Criteria**

- [ ] กรอกความยาวเท้าเป็น cm หรือ mm และกรอกความกว้างเท้าได้ (ไม่บังคับ)
- [ ] แสดงไซซ์ในทุกระบบ ได้แก่ US (Men/Women), UK, EU, JP/CM และ Mondopoint
- [ ] แสดงไซซ์เฉพาะแบรนด์ เช่น Nike, Adidas และ New Balance
- [ ] แสดงคำแนะนำเพิ่มเติม เช่น "แบรนด์นี้หน้าเท้าแคบ ถ้าเท้ากว้างแนะนำให้เพิ่มครึ่งไซซ์"

### US-04: แปลงไซซ์ข้ามภูมิภาค

> **ในฐานะ** ผู้ใช้ **ฉันต้องการ** แปลงไซซ์จากภูมิภาคหนึ่งไปอีกภูมิภาค **เพื่อ** ซื้อของจากต่างประเทศได้ถูกไซซ์

**Acceptance Criteria**

- [ ] เมื่อเลือกไซซ์ต้นทาง เช่น US M ระบบแสดงไซซ์ที่เทียบเท่าใน UK, EU, JP, KR และ CN
- [ ] มีหมายเหตุว่าการแปลงใช้ค่ามาตรฐานทั่วไป และค่าของแต่ละแบรนด์อาจต่างออกไป

### US-05: Admin จัดการ Size Chart

> **ในฐานะ** Admin **ฉันต้องการ** จัดการข้อมูล Size Chart **เพื่อ** ให้ข้อมูลในระบบถูกต้องและเป็นปัจจุบัน

**Acceptance Criteria**

- [ ] เพิ่ม แก้ไข หรือลบแบรนด์และ Size Chart ได้
- [ ] นำเข้าข้อมูลด้วยไฟล์ CSV หรือ Excel ได้
- [ ] ต้องระบุ **Source URL, Source Type และ Effective Date** ทุกครั้ง
- [ ] เก็บ Version History และย้อนกลับไปใช้เวอร์ชันเดิมได้
- [ ] ตั้งสถานะได้ ได้แก่ Draft, Verified หรือ Deprecated

---

## 5. User Flow

```text
[หน้าแรก SizeMate]
   │
   ├─► เลือกประเภท: เสื้อผ้า / รองเท้า / แปลงไซซ์
   │
   ▼
[กรอกข้อมูลร่างกาย] ── (ปุ่ม: วิธีวัด)
   │   เพศ, ส่วนสูง, น้ำหนัก, อก/เอว/สะโพก หรือ ความยาวเท้า
   ▼
[เลือกแบรนด์ + หมวดสินค้า + Fit Preference]
   │
   ▼
[ผลลัพธ์]
   ├─ ไซซ์แนะนำ + Confidence %
   ├─ ตารางเทียบไซซ์ทุกภูมิภาค
   ├─ เทียบกับแบรนด์อื่น (Optional)
   └─ แหล่งที่มา + วันที่อัปเดต
   │
   ▼
[Feedback] → "ใส่แล้วเป็นอย่างไร?" (Phase 2)
```

---

## 6. Data Model

### ER Overview

```text
brands 1───* size_charts 1───* size_chart_rows 1───* size_measurements
                 │
categories 1─────┘
regions 1────────┘

size_conversions (ตารางแปลงไซซ์มาตรฐาน)
users 1───* profiles 1───* profile_measurements
profiles 1───* fit_feedback *───1 size_charts
```

### Table Specification

#### `brands`

| Field | Type | Note |
|---|---|---|
| id | PK | |
| name | varchar | เช่น Uniqlo |
| origin_region | varchar | เช่น JP, US หรือ EU |
| fit_note | text | เช่น "ไซซ์เล็กกว่ามาตรฐาน" |
| logo_url | varchar | |

#### `size_charts` (ตารางหลักที่ใช้แก้ปัญหา Chart ไม่ตรงกัน)

| Field | Type | Note |
|---|---|---|
| id | PK | |
| brand_id | FK | |
| category_id | FK | เช่น tshirt, pants หรือ sneakers |
| gender | enum | men, women, unisex หรือ kids |
| region | varchar | Chart ของภูมิภาคไหน เช่น Uniqlo JP หรือ Uniqlo US |
| measurement_type | enum | **body** (ขนาดตัวคน) หรือ **garment** (ขนาดตัวเสื้อผ้า) |
| source_type | enum | official, marketplace หรือ user_submitted |
| source_url | varchar | |
| effective_date | date | |
| version | int | |
| status | enum | draft, verified หรือ deprecated |
| priority | int | ใช้เลือก Chart เมื่อมีหลายแหล่ง |

#### `size_chart_rows`

| Field | Type | Note |
|---|---|---|
| id | PK | |
| size_chart_id | FK | |
| size_label | varchar | เช่น S, M, L, 42 หรือ 27.5 |
| sort_order | int | |

#### `size_measurements`

| Field | Type | Note |
|---|---|---|
| id | PK | |
| row_id | FK | |
| measure_key | enum | chest, waist, hip, height, foot_length, foot_width หรือ inseam |
| min_value | decimal | เก็บเป็น **cm เสมอ** |
| max_value | decimal | เก็บเป็น **cm เสมอ** |

#### `size_conversions`

| Field | Type | Note |
|---|---|---|
| id | PK | |
| category | varchar | เช่น shoes หรือ tops |
| gender | enum | |
| base_key | int | ค่าอ้างอิงกลาง เช่น foot_length_mm |
| us / uk / eu / jp / kr / cn | varchar | ไซซ์ในแต่ละภูมิภาค |

> **Design Decision:** เก็บค่าทุกอย่างใน Database เป็นหน่วย **cm (metric)** แล้วค่อยแปลงตอนแสดงผล เพื่อลดความผิดพลาดในการคำนวณ

---

## 7. Size Recommendation Logic

### หลักการ

1. ดึง Size Chart ที่ตรงกับ brand, category, gender และ region โดยเลือก Chart ที่เป็น `verified` และมี `priority` สูงสุดก่อน
2. คำนวณคะแนนความพอดี (Fit Score) ของสัดส่วนแต่ละจุดเทียบกับช่วง min–max ของแต่ละไซซ์
3. ถ่วงน้ำหนักตามหมวดสินค้า เช่น เสื้อให้ความสำคัญกับรอบอก ส่วนกางเกงให้ความสำคัญกับรอบเอวและสะโพก
4. ปรับผลตาม Fit Preference
5. ถ้า Chart เป็นแบบ `garment` ให้บวก **Ease Allowance** (ระยะเผื่อ) ก่อนเทียบ

### น้ำหนักแนะนำ (Weights)

| Category | chest | waist | hip | height | foot_length |
|---|---|---|---|---|---|
| Tops | 0.6 | 0.2 | 0 | 0.2 | – |
| Pants | 0 | 0.5 | 0.4 | 0.1 | – |
| Dress | 0.4 | 0.3 | 0.3 | 0 | – |
| Shoes | – | – | – | – | 1.0 |

### ตัวอย่างโค้ด (Python)

```python
from dataclasses import dataclass


@dataclass
class Range:
    min: float
    max: float


CATEGORY_WEIGHTS = {
    "tops":  {"chest": 0.6, "waist": 0.2, "height": 0.2},
    "pants": {"waist": 0.5, "hip": 0.4, "height": 0.1},
    "dress": {"chest": 0.4, "waist": 0.3, "hip": 0.3},
    "shoes": {"foot_length": 1.0},
}

FIT_SHIFT_CM = {"slim": -2.0, "regular": 0.0, "loose": 3.0}


def dimension_score(value: float, r: Range, tolerance: float = 4.0) -> float:
    """คืนค่า 1.0 เมื่ออยู่ในช่วงพอดี และลดลงตามระยะที่ห่างออกไป"""
    if r.min <= value <= r.max:
        return 1.0
    distance = r.min - value if value < r.min else value - r.max
    return max(0.0, 1 - distance / tolerance)


def recommend_size(user: dict, chart_rows: list[dict], category: str,
                   fit: str = "regular") -> list[dict]:
    weights = CATEGORY_WEIGHTS[category]
    results = []

    for row in chart_rows:
        total, weight_sum = 0.0, 0.0
        for key, w in weights.items():
            if key not in user or key not in row["measures"]:
                continue  # ข้ามจุดที่ไม่มีข้อมูล
            shift = FIT_SHIFT_CM[fit] if key not in ("height", "foot_length") else 0
            value = user[key] + shift
            total += dimension_score(value, row["measures"][key]) * w
            weight_sum += w

        if weight_sum > 0:
            results.append({
                "size": row["size_label"],
                "confidence": round(total / weight_sum * 100, 1),
                "coverage": round(weight_sum, 2),  # ความครบถ้วนของข้อมูล
            })

    return sorted(results, key=lambda x: x["confidence"], reverse=True)


if __name__ == "__main__":
    chart = [
        {"size_label": "M", "measures": {"chest": Range(92, 98), "waist": Range(78, 84)}},
        {"size_label": "L", "measures": {"chest": Range(98, 104), "waist": Range(84, 90)}},
    ]
    print(recommend_size({"chest": 97, "waist": 85}, chart, "tops"))
```

### Business Rules

| Rule | รายละเอียด |
|---|---|
| **BR-01** | ถ้า Confidence สูงสุดต่ำกว่า 60% ให้แสดงคำเตือนว่า "ไม่มีไซซ์ที่พอดี" |
| **BR-02** | ถ้าไซซ์อันดับ 1 และ 2 มี Confidence ห่างกันไม่เกิน 10% ให้แสดงว่า "อยู่ระหว่าง 2 ไซซ์" |
| **BR-03** | ถ้าผู้ใช้กรอกข้อมูลไม่ถึง 50% ของน้ำหนักทั้งหมด (coverage < 0.5) ให้แจ้งว่าความแม่นยำต่ำ |
| **BR-04** | ถ้ามีหลาย Chart ที่ข้อมูลขัดกัน ให้ใช้ Chart ที่เป็น official และ verified ก่อน แล้วแสดงลิงก์ "ดูแหล่งอื่น" |
| **BR-05** | สำหรับรองเท้า ให้ปัดขึ้นเป็นครึ่งไซซ์ที่ใกล้ที่สุด และแนะนำให้เผื่อ 0.5–1.0 cm จากความยาวเท้าจริง |

---

## 8. API Specification

Base URL: `/api/v1`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/brands?q=uni` | ค้นหาแบรนด์ |
| GET | `/brands/{id}/charts` | ดู Size Chart ของแบรนด์ |
| POST | `/recommend` | ขอไซซ์แนะนำ |
| GET | `/convert?category=shoes&from=US&size=9&gender=men` | แปลงไซซ์ |
| POST | `/feedback` | ส่ง Feedback ผลการใส่ (Phase 2) |
| POST | `/admin/charts/import` | นำเข้าไฟล์ CSV (Admin) |

### ตัวอย่าง `POST /api/v1/recommend`

**Request**

```json
{
  "gender": "men",
  "unit": "cm",
  "measurements": { "height": 175, "chest": 97, "waist": 85 },
  "brand_id": 12,
  "category": "tops",
  "fit_preference": "regular"
}
```

**Response**

```json
{
  "brand": "Uniqlo",
  "chart_source": { "type": "official", "region": "JP", "updated": "2025-01-15" },
  "recommendations": [
    { "size": "L", "confidence": 91.5 },
    { "size": "M", "confidence": 84.0 }
  ],
  "note": "อยู่ระหว่าง M และ L — เลือก L หากชอบใส่สบาย",
  "conversions": { "US": "M", "EU": "48", "JP": "L" }
}
```

---

## 9. Tech Stack

| Layer | แนะนำ | เหตุผล |
|---|---|---|
| **Backend** | FastAPI | เร็ว มี Auto Docs (Swagger) และใช้ Pydantic ตรวจข้อมูลได้ดี |
| **ทางเลือก** | Django | มี Admin Panel สำเร็จรูป เหมาะกับงานของ Data Curator |
| **Database** | PostgreSQL | รองรับ Relation ที่ซับซ้อนและข้อมูล JSON |
| **ORM** | SQLAlchemy 2.0 + Alembic | Alembic ใช้จัดการ Migration |
| **Frontend** | Jinja2 + HTMX + Tailwind | เขียนด้วย Python เป็นหลักได้ ไม่ต้องใช้ React |
| **Prototype** | Streamlit | ทำ Demo ได้ภายใน 1–2 วัน |
| **Data Import** | pandas | อ่านไฟล์ CSV และ Excel |
| **Testing** | pytest | |
| **Deploy** | Docker + Railway / Render / Fly.io | |

> **คำแนะนำ:** ถ้าพัฒนาคนเดียว ให้เริ่มจาก **Django** เพื่อใช้ Admin ที่มีมาให้ หรือใช้ **Streamlit** ทดสอบไอเดียก่อน แล้วค่อยย้ายไป FastAPI เมื่อพร้อมเปิด API หรือทำ Extension

### Project Structure (FastAPI)

```text
sizemate/
├── app/
│   ├── main.py
│   ├── api/v1/            # routers: brands, recommend, convert
│   ├── models/            # SQLAlchemy models
│   ├── schemas/           # Pydantic schemas
│   ├── services/
│   │   ├── recommender.py
│   │   ├── converter.py
│   │   └── units.py
│   ├── templates/         # Jinja2
│   └── static/
├── data/seed/             # CSV size charts
├── migrations/            # Alembic
├── tests/
├── Dockerfile
├── pyproject.toml
└── README.md
```

---

## 10. Non-Functional Requirements

| หมวด | Requirement |
|---|---|
| **Performance** | API Recommend ตอบกลับภายใน 500 ms |
| **Usability** | ออกแบบแบบ Mobile-first รองรับภาษาไทยและอังกฤษ และได้ผลลัพธ์ภายใน 3 ขั้นตอน |
| **Privacy (PDPA)** | ข้อมูลสัดส่วนร่างกายเป็นข้อมูลส่วนบุคคล ต้องขอ Consent ให้ใช้งานแบบไม่ล็อกอินได้โดยเก็บข้อมูลใน Local Storage และให้ผู้ใช้ลบข้อมูลของตัวเองได้ |
| **Data Quality** | ทุก Chart ต้องมี Source และ Effective Date |
| **Accuracy** | Unit Test ต้องครอบคลุม Logic การแนะนำไซซ์และการแปลงหน่วย 100% |
| **SEO** | หน้า "Size Chart [Brand]" ต้องเป็น Static หรือ SSR เพื่อรับ Traffic จาก Google |

---

## 11. Risks & Mitigation

| ความเสี่ยง | ผลกระทบ | แนวทางแก้ |
|---|---|---|
| ลิขสิทธิ์และ ToS ในการ Scrape ข้อมูล | สูง | กรอกข้อมูลเองหรือให้ Community ส่งเข้ามา อ้างอิงแหล่งที่มา และตรวจ ToS ก่อน Scrape |
| Size Chart ล้าสมัย | กลาง | เก็บ `effective_date` แจ้งเตือนเมื่อข้อมูลเก่ากว่า 12 เดือน และให้ผู้ใช้ Report ได้ |
| ผู้ใช้วัดตัวผิด | สูง | มีคู่มือวัดตัวพร้อมภาพหรือวิดีโอ และตรวจจับค่าที่ผิดปกติ |
| Chart แบบ Body และ Garment ปนกัน | สูง | บังคับให้ระบุ `measurement_type` ทุกครั้ง |
| ข้อมูลน้อยในช่วงแรก | กลาง | เริ่มจากแบรนด์ยอดนิยมในไทยประมาณ 20–30 แบรนด์ |

---

## 12. ข้อเสนอแนะเพิ่มเติม

1. **แยก Body Size กับ Garment Size ให้ชัด:** เป็นสาเหตุหลักที่ Chart แต่ละแหล่งไม่ตรงกัน เพราะบางเว็บวัดตัวคน แต่บางเว็บวัดตัวเสื้อผ้า
2. **Region-specific Chart:** แบรนด์เดียวกันอาจใช้ Chart ต่างกันตามประเทศ เช่น Nike Asia กับ Nike US จึงควรให้ผู้ใช้เลือกประเทศที่จะซื้อได้
3. **Reference Size ("ไซซ์ที่ใส่อยู่"):** ให้ผู้ใช้กรอกข้อมูล เช่น "ใส่ Uniqlo M แล้วพอดี" เพื่อหาไซซ์ในแบรนด์อื่นได้โดยไม่ต้องวัดตัว ฟีเจอร์นี้มีโอกาสเป็น **Killer Feature** ของ SizeMate
4. **Fit Feedback Loop:** เก็บข้อมูลว่าไซซ์ที่แนะนำพอดีจริงหรือไม่ เพื่อนำไปปรับ Weight และ Tolerance และต่อยอดเป็น Machine Learning ในอนาคต
5. **ประมาณสัดส่วนจากส่วนสูงและน้ำหนัก:** สำหรับคนที่ไม่มีสายวัด ใช้ข้อมูลสัดส่วนเฉลี่ย (Anthropometric Data) ของแต่ละภูมิภาค และระบุชัดว่าเป็นค่าประมาณ
6. **ความกว้างเท้า (Wide / Narrow):** สำคัญมากสำหรับคนเอเชีย และ Chart ส่วนใหญ่ไม่มีข้อมูลนี้
7. **Kids Size:** แยกตามอายุและส่วนสูง เพราะเป็นกลุ่มที่พ่อแม่มีปัญหาบ่อย
8. **Monetization (อนาคต):** ทำ Affiliate Link ไปยังร้านค้า หรือขาย API ให้ร้านค้าออนไลน์

---

## 13. Milestones

| Sprint | ระยะเวลา | Deliverable |
|---|---|---|
| **Sprint 0** | 1 สัปดาห์ | Setup Project, DB Schema และเก็บข้อมูล 10 แบรนด์ |
| **Sprint 1** | 2 สัปดาห์ | Admin, Import CSV และ Unit Converter |
| **Sprint 2** | 2 สัปดาห์ | Recommendation Engine สำหรับเสื้อผ้าและรองเท้า พร้อม Unit Test |
| **Sprint 3** | 2 สัปดาห์ | Frontend แบบ Mobile-first และคู่มือวัดตัว |
| **Sprint 4** | 1 สัปดาห์ | UAT, Bug Fix และ Deploy MVP |

**รวมประมาณ 8 สัปดาห์**

---

## 14. Open Questions

ต้องตัดสินใจเรื่องเหล่านี้ก่อนเริ่มพัฒนา

- [ ] MVP จะเริ่มจาก **เสื้อผ้าหรือรองเท้าก่อน**? (แนะนำ **รองเท้า** เพราะข้อมูลเป็นมาตรฐานกว่าและวัดง่ายกว่า)
- [ ] กลุ่มเป้าหมายหลักคือ **คนไทยที่ซื้อของในไทย** หรือ **คนที่ซื้อของจากต่างประเทศ**?
- [ ] ต้องมีระบบสมาชิกตั้งแต่ MVP หรือไม่?
- [ ] ข้อมูล Size Chart จะได้มาจากไหน: กรอกเอง, Scrape หรือให้ Community ช่วยส่ง?
- [ ] SizeMate เป็นโปรเจกต์ส่วนตัว พอร์ตโฟลิโอ หรือมีแผนทำเชิงธุรกิจ? (มีผลต่อการเลือก Stack และการวางแผน Scale)

---

## Change Log

| Version | Date | Author | Description |
|---|---|---|---|
| v0.1 | - | SA/BA | Initial draft |