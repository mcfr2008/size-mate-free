# 👕 SizeMate Free

**ภาษาไทย** · [English](README.en.md)

### ใส่สัดส่วนร่างกายแล้วได้ไซต์แนะนำจากตารางทางการของแบรนด์ — ไทย/อังกฤษในหน้าเดียว

ใช้เทียบไซต์เสื้อ กางเกง เดรส และรองเท้าจาก **17 แบรนด์** ที่นำเข้าตารางที่ระบุหน่วยชัดเจนแล้ว
รองรับการแปลงไซต์รองเท้าข้ามภูมิภาค และแสดงแหล่งอ้างอิงบนหน้าเว็บว่าหมวดไหนมีตารางยืนยันแล้ว (**7 หมวดต่อแบรนด์**)

## 💡 ช่วยเรื่องอะไร

ตารางไซต์ออนไลน์ของแต่ละแบรนด์อยู่คนละที่ บางแบรนด์ (เช่น Zara) ให้เฉพาะ **Product Measurements ต่อสินค้า** ไม่มีตารางร่างกายกลาง
SizeMate **เก็บเฉพาะตัวเลขที่คัดลอกจากแหล่งทางการ** แล้วใช้แนะนำไซต์ — หมวดที่ยังไม่มีตารางยืนยันจะไม่ถูกแนะนำ

| สถานการณ์ | SizeMate ทำอะไร |
| --- | --- |
| ซื้อเสื้อ Nike ออนไลน์ | แนะนำไซต์จากตาราง Nike US ตามรอบอก/เอว |
| ใส่ยูนิโคล่ได้ไซส์ M อยากซื้อแบรนด์อื่น | เลือกแบรนด์กับไซส์ที่ใส่ได้อยู่แล้ว แล้วเลือกแบรนด์ที่อยากซื้อ |
| เทียบรองเท้า Adidas กับความยาวเท้า | แนะนำไซต์และแปลง US/UK/EU/JP คร่าวๆ |
| ดูว่าแบรนด์ไหนนำเข้าครบ | หน้าแหล่งข้อมูลแสดง **X/7** ต่อแบรนด์ และลิงก์ตัวอย่างสินค้า |
| Zara เดรส/เสื้อผ้า | ใช้ **flat garment cm** จาก PDP ตัวอย่าง (ไม่ใช่ตารางร่างกายกลาง) |

## 🗺️ ทำงานยังไง

```mermaid
flowchart LR
    A["📏 สัดส่วน<br/>ผู้ใช้ cm"] --> B["🏷️ เลือกแบรนด์<br/>หมวด เพศ"]
    B --> C["📋 ตารางยืนยัน<br/>official / garment"]
    C --> D(["✅ ไซต์แนะนำ<br/>+ ลิงก์ต้นทาง"])
```

ข้อมูลตัวอย่าง (`example.com`) เก็บใน DB เพื่อ dev เท่านั้น **ไม่ถูกใช้แนะนำไซต์**

## 👋 อยากทำอะไร

| อยากทำอะไร | ไปที่ |
| --- | --- |
| 🚀 **ลองบนเครื่อง** ไม่ต้องตั้งค่ามาก | [ลองใช้ใน 3 ขั้น](#try) |
| 🌐 **เปิดหน้าเว็บ** แนะนำไซต์ | [หน้าเว็บ](#web) |
| 🧩 **เรียก API** จากโปรแกรมอื่น | [เชื่อมกับโปรแกรมอื่น](#connect) |
| 📊 **ดูแบรนด์ที่นำเข้าแล้ว** | [แบรนด์และความครอบคลุม](#brands) |
| 🧪 **รันเทสต์** | [ทดสอบ](#tests) |
| 🏗️ **โครงสร้างโค้ด** | [โครงโปรเจกต์](#structure) |

<a id="try"></a>

## ⚡ ลองใช้ใน 3 ขั้น

ใช้กับ **Mac หรือ Linux** (Windows ใช้ได้ถ้ามี Python 3.11+ และ Git) แนะนำ **Python 3.12**

**1. โหลดโปรแกรม** ถ้ามีโฟลเดอร์นี้อยู่แล้ว ข้ามไปขั้นที่ 2 ได้เลย

```bash
git clone https://github.com/mcfr2008/size-mate-free.git ~/size-mate-free
```

✅ มีโฟลเดอร์ `size-mate-free` ในเครื่อง

**2. ติดตั้งและเปิดเซิร์ฟเวอร์**

```bash
cd ~/size-mate-free
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
python manage.py migrate
python manage.py seed_db
python manage.py runserver
```

หรือใช้สคริปต์ (migrate + seed แล้วเปิดเซิร์ฟเวอร์, หยุดโปรเซสบนพอร์ต 8000 ก่อน):

```bash
./scripts/restart-dev.sh
```

✅ เห็นข้อความว่า Django development server ที่พอร์ต **8000**

**3. เปิดเบราว์เซอร์**

เข้า <http://127.0.0.1:8000> เลือกหมวดกับเพศ แล้วเลือกแบรนด์ที่อยากซื้อ

มีสองทางในการหาไซส์

- **วัดจากตัว** กรอกสัดส่วน วิธีวัดกดเปิดปิดได้ในฟอร์ม
- **เทียบจากไซส์ที่ใส่ได้** เลือกแบรนด์กับไซส์ที่ใส่พอดีอยู่แล้ว ระบบเทียบเข้าตารางของแบรนด์ที่อยากซื้อ

✅ ได้ผลแนะนำพร้อมลิงก์ตารางต้นทาง (ถ้ามีตารางยืนยันสำหรับหมวดนั้น)

ถ้าจะปิดโปรแกรม ให้กลับไปที่ Terminal แล้วกด `Ctrl+C`

> [!WARNING]
> นี่คือ **โหมดพัฒนา / ทดลอง** (`DEBUG=True`, คีย์ลับใน repo)
> **อย่าเปิดให้อินเทอร์เน็ตเข้าตรงๆ** ก่อนตั้งค่า production ที่ถูกต้อง

คัดลอก `.env.example` เป็น `.env` ได้ (ไม่บังคับใน dev) — โหมด production ตั้ง `DJANGO_DEBUG=0` แล้วใส่ `DJANGO_SECRET_KEY` และ `DJANGO_ALLOWED_HOSTS`

### รันด้วย Docker

image รันด้วย `gunicorn` ปิด `DEBUG` และติดตั้ง Tesseract (ไทย/อังกฤษ) สำหรับอ่านรูป ต้องส่ง secret key และชื่อโฮสต์ตอนรัน

```bash
docker build -t sizemate .
docker run -p 8000:8000 \
  -e DJANGO_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(50))')" \
  -e DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1 \
  sizemate
```

เมื่อเปิดใช้ผ่าน HTTPS เท่านั้นแล้ว จึงตั้ง `DJANGO_SECURE_SSL_REDIRECT=1` และ `DJANGO_SECURE_HSTS_SECONDS` (เบราว์เซอร์จะจำค่า HSTS ไว้)

การอ่านรูปจำกัด 10 ครั้งต่อนาทีต่อ IP โดยนับแยกตาม worker ถ้าอยู่หลัง reverse proxy ผู้ใช้อาจถูกนับรวมเป็น IP เดียว ควรจำกัดที่ proxy

ถ้ารัน `DEBUG=0` โดยไม่ใช้ Docker ให้รัน `python manage.py collectstatic` ก่อน

<a id="web"></a>

## 🌐 หน้าเว็บ

- สลับภาษา **ไทย / English** ได้ในหน้าเดียวกัน
- **วัดจากตัว** หรือ **เทียบจากไซส์ที่ใส่ได้**
- การ์ด **วิธีวัด** กดเปิดปิดได้ พร้อมรูปและขั้นตอนตามแบรนด์
- แผง **แหล่งอ้างอิงข้อมูล** แยกลิงก์แคตตาล็อกกับตารางที่นำเข้าจริง
- ท้ายหน้าระบุผู้เขียน **Kitipong Janpeng** ต้นทาง GitHub และเครดิตเทมเพลต **Tabler**
- KPI แบรนด์ที่มีอย่างน้อย 1 หมวดยืนยัน: ปัจจุบัน **17/17** แบรนด์

<a id="connect"></a>

## 🧩 เชื่อมกับโปรแกรมอื่น

REST API บนพอร์ตเดียวกับหน้าเว็บ (ค่าเริ่มต้น `8000`)

```mermaid
sequenceDiagram
    participant C as 💻 ไคลเอนต์
    participant S as 👕 SizeMate
    C->>S: GET /api/v1/brands
    S-->>C: รายชื่อแบรนด์ + logo
    C->>S: POST /api/v1/recommend
    S-->>C: ไซต์แนะนำ + chart_source.url
```

ตัวอย่างแนะนำไซต์เสื้อ (ไม่ต้อง CSRF เพราะ API ตั้ง `csrf_exempt`):

```bash
curl -s http://127.0.0.1:8000/api/v1/brands | python3 -m json.tool | head

curl -s http://127.0.0.1:8000/api/v1/recommend \
  -H 'Content-Type: application/json' \
  -d '{
    "gender": "women",
    "unit": "cm",
    "measurements": {"height": 165, "chest": 90, "waist": 74, "hip": 98},
    "brand_id": 1,
    "category": "tops",
    "fit_preference": "regular"
  }'
```

> แทน `brand_id` ด้วยค่าจริงจาก `/api/v1/brands` (ลำดับ id อาจต่างกันตาม DB)

| เส้นทาง | คำอธิบาย |
| --- | --- |
| `GET /api/v1/source` | ผู้เขียน ที่เก็บโค้ดต้นทาง และเครดิต Tabler |
| `GET /api/v1/brands?q=` | ค้นหาแบรนด์ |
| `GET /api/v1/brands/{id}/charts` | ตารางที่ผูกกับแบรนด์ |
| `GET /api/v1/brands/{id}/sizes?category=&gender=` | ไซส์ในตารางที่ยืนยันแล้ว |
| `GET /api/v1/brands/{id}/measurement-guide?category=&gender=` | วิธีวัดของหมวดนั้น |
| `POST /api/v1/recommend` | แนะนำไซต์ ใส่ `known_fit: {brand_id, size_label}` เมื่อเทียบจากไซส์ที่ใส่ได้ |
| `GET /api/v1/convert?category=shoes&from=US&size=9&gender=men` | แปลงไซต์รองเท้าคร่าวๆ |
| `POST /api/v1/ocr/measurements` | อ่านตัวเลขที่มีป้ายจากรูปตารางหรือป้ายไซส์ ไม่เก็บรูป ต้องมีโปรแกรม `tesseract` ในเครื่อง |

<a id="brands"></a>

## 📊 แบรนด์และความครอบคลุม

หมวดมาตรฐาน **7 ช่องต่อแบรนด์:** เสื้อชาย/หญิง กางเกงชาย/หญิง เดรสหญิง รองเท้าชาย/หญิง

| แบรนด์ | หมายเหตุสำคัญ |
| --- | --- |
| Nike, Adidas, H&M, PUMA, Levi's, New Balance, ASICS, COS, Uniqlo | ตารางกลาง/ทางการตาม region ที่ระบุในแหล่งข้อมูล |
| MUJI, GU | ตารางตัวเปล่าซม. จากญี่ปุ่น (เสื้อ กางเกง เดรส) รองเท้าใช้ MUJI US และตารางเฉพาะรุ่นของ GU US (High Top Sneakers และ Oxford) |
| Gap | ตาราง UK ที่พิมพ์ซม.คู่กับนิ้ว (เสื้อ กางเกง เดรส) รองเท้าใช้ตาราง Gap Japan |
| Warrix | เสื้อเชียร์ทีมชาติไทย 2024/25 รุ่น WA-243FBATH53 ใช้รอบอกของตัวเสื้อ โดยแปลงนิ้วเป็นซม. |
| Nanyang | รองเท้าแตะ KHYA รุ่นปี 2562 ใช้ช่วงความยาวเท้าเป็นซม. |
| Decathlon, Lacoste | ครบ 7 หมวดจากหน้า US รองเท้าใช้เซนติเมตรที่พิมพ์ไว้ เสื้อผ้า Decathlon แปลงจากนิ้ว |
| Zara | **7/7** จาก Product Measurements บน PDP ตัวอย่าง (เสื้อผ้า flat cm, รองเท้า usable length cm) — ไม่ใช่ตารางร่างกายกลาง |

นโยบายนำเข้า: ดูหัวข้อใน `app/official_charts.py` — **ไม่เดาตัวเลข** ถ้าแหล่งไม่ระบุหน่วย

<a id="tests"></a>

## 🧪 ทดสอบ

```bash
pytest -q
```

รองรับ `pytest-django` (`DJANGO_SETTINGS_MODULE=config.settings`)

<a id="structure"></a>

## 🏗️ โครงโปรเจกต์

| โฟลเดอร์ | หน้าที่ |
| --- | --- |
| `config/` | Django settings, URL หลัก |
| `sizemate/` | Models, views, seed, migrations |
| `app/official_charts.py` | ตารางทางการ (Python) |
| `app/brand_source_catalog.py` | ลิงก์แคตตาล็อกต่อหมวด |
| `app/services/` | แนะนำไซต์ แปลงหน่วย รองเท้า |
| `app/templates/` + `app/static/` | UI (Jinja2 + Tabler) |
| `sizemate.db` | SQLite (สร้าง/อัปเดตเมื่อ migrate + seed) |

Stack: **Django 5**, Jinja2

## 📍 ตอนนี้ทำถึงไหนแล้ว

| ส่วน | สถานะ |
| --- | --- |
| หน้าเว็บแนะนำไซต์ ไทย/อังกฤษ | ✅ ใช้ได้ |
| 17 แบรนด์ มีตารางยืนยันอย่างน้อย 1 หมวด | ✅ |
| Zara ครบ 7 หมวด (garment / product PD) | ✅ |
| ย้ายจาก FastAPI มา Django | ✅ |
| ตัวแปร env สำหรับ production (`SECRET_KEY`, `ALLOWED_HOSTS`) | ✅ |
| ล็อกอิน / auth | 📅 ยังไม่มี |
| แสดง `measurement_type=garment` ในผลแนะนำ UI | ✅ |
| วิธีวัดตามแบรนด์/หมวด (ก่อนกดแนะนำ) | ✅ |
| แผนภาพจุดวัด + โหมด garment flat / ease ต่อหมวด Zara | ✅ |
| เทียบไซส์จากแบรนด์ที่ใส่ได้อยู่แล้ว | ✅ |
| เครดิตผู้เขียนและ Tabler (`LICENSE`, `NOTICE`, ท้ายหน้า, `/api/v1/source`) | ✅ |

## ❓ คำถามที่พบบ่อย

**ต้องต่ออินเทอร์เน็ตไหม**
ต้องต่อตอน `pip install` และเวลาเปิดลิงก์แบรนด์ในเบราว์เซอร์ การแนะนำไซต์ทำงานบนเครื่องคุณ

**ทำไมแนะนำ Zara แล้วตัวเลขดูเหมือนเสื้อ ไม่ใช่ร่างกาย**
Zara ใช้ **ความยาว/รอบเสื้อผ้าแบบวัดราบ (flat)** จากหน้าสินค้า เลือกได้ว่าจะกรอก **รอบร่างกาย** (ระบบปรับ ease เฉพาะเมื่อแหล่งระบุค่านี้) หรือ **ค่าจาก Product Measurements** โดยตรง ถ้าแหล่งไม่ได้ระบุ ease ระบบจะไม่เดา และแสดงช่วงที่ตีพิมพ์แทน

**ไซต์รองเท้าแปลงแล้วใช้ซื้อได้เลยไหม**
ค่าแปลงเป็น **ประมาณการ** ไซต์จริงขึ้นกับรุ่นและแบรนด์ — ควรเทียบกับตารางสินค้าที่ซื้อ

## 👤 ที่มาของโค้ด

SizeMate เป็นงานของ **Kitipong Janpeng** ต้นทางที่ตรวจได้คือ [github.com/mcfr2008/size-mate-free](https://github.com/mcfr2008/size-mate-free)

สัญญาอนุญาต MIT อยู่ใน `LICENSE` รายการเครดิตที่ต้องเก็บไว้เมื่อก็อปหรือเอาไปทำต่ออยู่ใน `NOTICE` หน้าเว็บและ `GET /api/v1/source` ชี้ที่เดียวกัน

หน้าตาใช้ [Tabler](https://github.com/tabler/tabler) (MIT, The Tabler Authors) ไอคอน Tabler Icons และฟอนต์ IBM Plex Sans Thai ระบุลิขสิทธิ์ไว้ใน `NOTICE`

## 🖼️ โลโก้แบรนด์

ไฟล์ SVG/PNG ใน `app/static/brands/` มาจาก Simple Icons, Wikimedia Commons และ favicon COS ตามที่ระบุใน commit ประวัติ — ใช้เพื่อระบุแบรนด์ใน UI เท่านั้น เครื่องหมายการค้าเป็นของเจ้าของแต่ละแบรนด์

## 📚 เอกสารเพิ่มเติม

| เอกสาร | มีอะไร |
| --- | --- |
| [README.en.md](README.en.md) | English overview |
| [research_notes/ตารางไซต์แบรนด์สากล/](research_notes/ตารางไซต์แบรนด์สากล/) | บันทึกค้นคว้าตารางแบรนด์ |
| [Handoff/Markdown.md](Handoff/Markdown.md) | บริบท MVP / API เดิม |