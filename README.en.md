# 👕 SizeMate Free

[ภาษาไทย](README.md) · **English**

### Enter body measurements, get size suggestions from official brand charts — Thai/English UI

Compare apparel and shoe sizes across **17 brands** using imported charts with **stated units**, plus rough cross-region shoe conversion and a data-sources panel showing verified coverage (**7 slots per brand**).

## 💡 What it helps with

Brand size guides live in different places; some brands (e.g. Zara) only publish **per-product Product Measurements**, not a central body chart.
SizeMate stores **only numbers copied from official sources** and uses them for recommendations — unverified categories return no chart (no sample fallback).

| Situation | SizeMate |
| --- | --- |
| Buying Nike tops online | Suggests size from Nike US tops chart |
| A Uniqlo medium already fits, buying another brand | Pick the worn brand and size, then the brand to buy |
| Matching Adidas shoes to foot length | Suggests size + rough US/UK/EU/JP conversion |
| Seeing import progress | Home “data sources” shows **X/7** per brand and catalog links |
| Zara apparel | Uses **flat garment cm** from sample PDPs |

## 🗺️ How it works

```mermaid
flowchart LR
    A["📏 User<br/>measurements"] --> B["🏷️ Brand<br/>category gender"]
    B --> C["📋 Verified chart<br/>body or garment"]
    C --> D(["✅ Suggested sizes<br/>+ source URL"])
```

Sample `example.com` charts in the DB are for development only — **not used for recommendations**.

## 👋 Quick navigation

| Goal | Section |
| --- | --- |
| 🚀 **Try locally** | [3-step setup](#try) |
| 🌐 **Use the web UI** | [Web UI](#web) |
| 🧩 **Call the API** | [Integration](#connect) |
| 📊 **Brand coverage** | [Brands](#brands) |
| 🧪 **Run tests** | [Tests](#tests) |
| 🏗️ **Project layout** | [Structure](#structure) |

<a id="try"></a>

## ⚡ Try in 3 steps

**Mac or Linux** recommended; **Python 3.11+** (3.12 suggested), **Git**.

**1. Clone** (skip if you already have the repo)

```bash
git clone https://github.com/mcfr2008/size-mate-free.git ~/size-mate-free
```

**2. Install and run**

```bash
cd ~/size-mate-free
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
python manage.py migrate
python manage.py seed_db
python manage.py runserver
```

Or: `./scripts/restart-dev.sh` (migrate, seed, then run — frees port 8000 first)

**3. Open** <http://127.0.0.1:8000>. Pick category, gender, and the brand to buy.

Two ways to get a size:

- **Measure yourself.** The how-to-measure card opens and closes in the form.
- **From a size that fits.** Pick a brand and size you already wear. SizeMate maps that chart onto the brand you want to buy.

Press `Ctrl+C` in the terminal to stop.

> [!WARNING]
> **Dev/demo mode** (`DEBUG=True`, dev secret in repo). Do not expose directly to the public internet without proper production settings.

Copy `.env.example` to `.env` (optional in dev). For production set `DJANGO_DEBUG=0` plus `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS`.

### Run with Docker

The image serves with `gunicorn`, has `DEBUG` off and includes Tesseract (Thai/English) for reading photos. Pass a secret key and host names at run time.

```bash
docker build -t sizemate .
docker run -p 8000:8000 \
  -e DJANGO_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(50))')" \
  -e DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1 \
  sizemate
```

Set `DJANGO_SECURE_SSL_REDIRECT=1` and `DJANGO_SECURE_HSTS_SECONDS` only once the site is served over HTTPS alone (browsers remember HSTS).

Photo reading is limited to 10 per minute per IP, counted per worker. Behind a reverse proxy all users may share one IP, so limit at the proxy instead.

To run with `DEBUG=0` outside Docker, run `python manage.py collectstatic` first.

<a id="web"></a>

## 🌐 Web UI

- **Thai / English** toggle
- **Measure yourself** or **from a size that fits**
- Collapsible **how to measure** card, with a figure and brand-specific steps
- **Data sources** panel: catalog links vs verified imported charts
- Footer names **Kitipong Janpeng**, the GitHub source, and the **Tabler** template
- **17/17** brands with at least one verified slot (current KPI)

<a id="connect"></a>

## 🧩 Integration

REST on the same port as the UI (default `8000`).

```bash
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

Use real `brand_id` values from `GET /api/v1/brands`.

| Route | Purpose |
| --- | --- |
| `GET /api/v1/source` | Author, canonical repository, and Tabler credit |
| `GET /api/v1/brands?q=` | List/search brands |
| `GET /api/v1/brands/{id}/charts` | Charts for brand |
| `GET /api/v1/brands/{id}/sizes?category=&gender=` | Size labels on the verified chart |
| `GET /api/v1/brands/{id}/measurement-guide?category=&gender=` | How to measure for that slot |
| `POST /api/v1/recommend` | Size recommendation. Send `known_fit: {brand_id, size_label}` to start from a size that already fits |
| `GET /api/v1/convert?...` | Rough shoe conversion |
| `POST /api/v1/ocr/measurements` | Read labelled numbers from a chart or tag photo. The photo is not stored. Requires the `tesseract` program |

<a id="brands"></a>

## 📊 Brands and coverage

Standard **7 slots:** men/women tops & pants, women dress, men/women shoes.

| Brand | Notes |
| --- | --- |
| Nike, Adidas, H&M, PUMA, Levi's, New Balance, ASICS, COS, Uniqlo | Official charts for the region named in each source |
| MUJI, GU | Japan body charts in cm for tops, pants, and dresses. Shoes use MUJI US and model-specific GU US charts (High Top Sneakers and Oxford) |
| Gap | UK guide centimetre columns for tops, pants, and dresses. Shoes use Gap Japan |
| Warrix | Thailand 2024/25 Cheer Jersey WA-243FBATH53, garment chest converted from inches to cm |
| Nanyang | 2019 KHYA flip-flops, foot-length ranges in cm |
| Decathlon, Lacoste | All 7 slots from the US guide. Shoe lengths use printed centimetres. Decathlon apparel is converted from stated inches |
| Zara | **7/7** from sample-product Product Measurements (flat garment cm, usable shoe length cm) — not a central body chart |

Import policy: see `app/official_charts.py` — no guessed numbers without units.

<a id="tests"></a>

## 🧪 Tests

```bash
pytest -q
```

<a id="structure"></a>

## 🏗️ Project structure

| Path | Role |
| --- | --- |
| `config/` | Django settings & URLs |
| `sizemate/` | Models, views, seed |
| `app/` | Official charts, catalog, services, UI assets |
| `sizemate.db` | SQLite |

Stack: **Django 5**, Jinja2.

## 📍 Status

| Area | Status |
| --- | --- |
| Web UI + API | ✅ |
| 17 brands with ≥1 verified slot | ✅ |
| Zara 7/7 garment/product charts | ✅ |
| Brand-specific measure guides (pre-recommend) | ✅ |
| Match a new brand from a size that already fits | ✅ |
| Author and Tabler credit (`LICENSE`, `NOTICE`, footer, `/api/v1/source`) | ✅ |
| Django migration (from FastAPI) | ✅ |
| Env-based production settings | ✅ |
| Auth / login | 📅 planned |

## Source

SizeMate is by **Kitipong Janpeng**. The canonical repository is [github.com/mcfr2008/size-mate-free](https://github.com/mcfr2008/size-mate-free).

The MIT license is in `LICENSE`. `NOTICE` lists the credits a copy or derivative must keep. The site footer and `GET /api/v1/source` point at the same origin.

The interface uses [Tabler](https://github.com/tabler/tabler) (MIT, The Tabler Authors). Tabler Icons and IBM Plex Sans Thai are credited in `NOTICE`.

## ❓ FAQ

**Internet required?** For install and opening brand URLs; recommendations run locally.

**Why does Zara use garment numbers?** Product Measurements on PDPs are flat garment cm. Body input uses ease only when that chart states it. If the source does not state ease, SizeMate does not guess a size and shows the published ranges.

**Are shoe conversions exact?** Approximate only — always check the product page.

## 🖼️ Brand logos

Assets under `app/static/brands/` — Simple Icons, Wikimedia, COS favicon derivative; trademarks belong to respective owners.