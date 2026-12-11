# Zara, H&M and COS official size-chart research

**Research scope:** Official brand-owned websites or brand-published PDFs for the currently seeded SizeMate slices: tops (men and women), pants (men), dresses (women), and shoes (unisex).  
**Access date:** 2026-12-08.  
**Result:** No qualifying measurement table was visible in the official pages retrieved during this research run. Therefore, no numeric measurement rows are reported and none of these charts should be marked verified or used to replace seed values on this evidence alone.

## Source access log

| Brand | Market attempted | Official source URL | Expected page/topic | Access result on 2026-12-08 | Chart title / source date |
|---|---|---|---|---|---|
| Zara | US | https://www.zara.com/us/en/help-center/SizeGuide | Zara Help Center size-guide path | `web_fetch` returned HTTP 403; a direct HTTP request returned HTTP 404. No page text or table was visible. The URL is an attempted official locator, not a verified chart source. | Not visible; source date unavailable |
| H&M | US | https://www2.hm.com/en_us/customer-service/sizeguide.html | H&M customer-service size-guide path | `web_fetch` and direct HTTP requests returned HTTP 403. No page text or table was visible. | Not visible; source date unavailable |
| COS | US/USD | https://www.cos.com/en_usd/customer-service/size-guide.html | COS customer-service size-guide path | `web_fetch` redirected to `https://www.cos.com/index.html` country selection; direct HTTP request returned HTTP 403. No size chart or table was visible. | Not visible; source date unavailable |

These are official-brand domains and attempted page paths, but the inaccessible pages do **not** establish that the current chart title, content, market applicability, or source date matches the path. No brand-published PDF with an inspectable chart was obtained. No alternative regional chart was visible, so there is no verified basis to distinguish or combine US, UK, EU, or other size labels.

## Machine-friendly coverage table

The requested table schema is preserved below. Empty numeric fields mean no value was visible in a qualifying official source; they do not mean zero or a point-size mapping. `unavailable_unverified` means the category could not be verified from an accessible official chart during this research run, not that the brand necessarily lacks such a chart.

| brand | category | gender | region | size_label | measurement key | min | max | unit | source URL |
|---|---|---|---|---|---|---:|---:|---|---|
| Zara | tops | men | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www.zara.com/us/en/help-center/SizeGuide |
| Zara | tops | women | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www.zara.com/us/en/help-center/SizeGuide |
| Zara | pants | men | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www.zara.com/us/en/help-center/SizeGuide |
| Zara | dresses | women | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www.zara.com/us/en/help-center/SizeGuide |
| Zara | shoes | unisex | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www.zara.com/us/en/help-center/SizeGuide |
| H&M | tops | men | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www2.hm.com/en_us/customer-service/sizeguide.html |
| H&M | tops | women | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www2.hm.com/en_us/customer-service/sizeguide.html |
| H&M | pants | men | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www2.hm.com/en_us/customer-service/sizeguide.html |
| H&M | dresses | women | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www2.hm.com/en_us/customer-service/sizeguide.html |
| H&M | shoes | unisex | US (attempted; chart region unverified) | unavailable_unverified | unavailable |  |  |  | https://www2.hm.com/en_us/customer-service/sizeguide.html |
| COS | tops | men | US/USD page attempted; chart region unverified | unavailable_unverified | unavailable |  |  |  | https://www.cos.com/en_usd/customer-service/size-guide.html |
| COS | tops | women | US/USD page attempted; chart region unverified | unavailable_unverified | unavailable |  |  |  | https://www.cos.com/en_usd/customer-service/size-guide.html |
| COS | pants | men | US/USD page attempted; chart region unverified | unavailable_unverified | unavailable |  |  |  | https://www.cos.com/en_usd/customer-service/size-guide.html |
| COS | dresses | women | US/USD page attempted; chart region unverified | unavailable_unverified | unavailable |  |  |  | https://www.cos.com/en_usd/customer-service/size-guide.html |
| COS | shoes | unisex | US/USD page attempted; chart region unverified | unavailable_unverified | unavailable |  |  |  | https://www.cos.com/en_usd/customer-service/size-guide.html |

## Category-specific findings and limitations

- **Tops, men and women:** No chest, bust, waist, or hip values could be charted. No source was available to determine whether the brand chart uses body measurements or garment measurements.
- **Pants, men:** No waist or hip ranges, size labels, or sizing-system region could be charted.
- **Dresses, women:** No bust/chest, waist, or hip ranges could be charted.
- **Shoes, unisex:** No foot-length values in cm/mm and no label-to-length mapping could be charted. Do not infer foot length from US/UK/EU shoe-size conversions.
- **Regional distinctions:** No exact regional chart table was visible. The US or US/USD page paths above are access attempts only; they do not prove that the linked content is a US chart. No region-specific labels have been merged.
- **Source ambiguity:** Zara returned both 403 and 404 depending on retrieval method; this is inconclusive about current page existence or content. H&M's and COS's 403 responses and COS's country-selector redirect prevented inspection. Access failures are not evidence that a brand has no official guide.
- **Verification status:** All requested categories remain unverified and unavailable for numeric extraction from this evidence. Do not promote sample data to “official” or “verified” based on these URLs alone. Revisit the official pages or an official brand-published PDF when the exact table can be opened and checked.

## Seed-data note

The current `app/seed.py` seeds a shared set of sample rows for every brand, with chart URLs under `example.com` and `status="verified"`. Those placeholders are not official chart citations. This research did not provide verified primary-source measurements to replace them; treat all requested Zara, H&M, and COS slices as needing source verification rather than substituting guessed values.
