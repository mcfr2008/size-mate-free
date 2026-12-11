# SizeMate

ระบบแนะนำไซต์เสื้อผ้าและรองเท้า รวมการแปลงไซต์ข้ามภูมิภาค รองรับภาษาไทยและอังกฤษ

## เริ่มใช้งาน

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
uvicorn app.main:app --reload
```

เปิด [http://127.0.0.1:8000](http://127.0.0.1:8000)

## API

- `GET /api/v1/brands?q=uni`
- `GET /api/v1/brands/{id}/charts`
- `POST /api/v1/recommend`
- `GET /api/v1/convert?category=shoes&from=US&size=9&gender=men`
- `POST /api/v1/feedback`
- `POST /api/v1/admin/charts/import`

เอกสาร Swagger: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## โลโก้แบรนด์

ไฟล์ SVG ของ Uniqlo, Nike, Adidas, Zara, New Balance และ Puma มาจาก Simple Icons 16.40.0 ภายใต้ CC0 1.0 ส่วน ASICS, H&M และ Levi's ใช้ไฟล์เวกเตอร์ public domain จาก [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Asics_Logo.svg), [H&M](https://commons.wikimedia.org/wiki/File:H%26M-Logo.svg) และ [Levi's](https://commons.wikimedia.org/wiki/File:Levi%27s_logo.svg) ตามลำดับ; COS ดัดแปลงจาก favicon ของเว็บไซต์ทางการเป็น PNG พื้นโปร่งใส โลโก้และเครื่องหมายการค้าเป็นของเจ้าของแต่ละแบรนด์ และใช้ใน SizeMate เพื่อระบุแบรนด์เท่านั้น

## Tests

```bash
pytest -q
```
