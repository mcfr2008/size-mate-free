# Official size-chart research: Uniqlo, Nike, Adidas

Research performed/accessed: **2026-12-08**.

## Which official charts are directly verified?

### Takeaway

Only Nike's women's tops chart was available with an exact, inspectable body-measurement table in this research pass. It was checked separately on Nike's US and UK official sites. No values are supplied for other brand/category slices because an exact official chart table was not verified.

### Cited Findings

- **Nike, “Women's Tops & Tees Size Chart,” US market (`en-US`)** — [official page](https://www.nike.com/size-fit/womens-tops-alpha). The page states that chart measurements are body measurements. Its chart includes alpha labels `XXS` through `XXL` and extended labels `0X` through `4X`; body-measurement keys are Bust, Waist, and Hip. The interactive chart supplies Imperial and Metric values. The rows below use the published Metric values, not calculations from inches.
- **Nike, “Women's tops & tees size chart,” UK market (`en-GB`)** — [official page](https://www.nike.com/gb/size-fit/womens-tops-alpha). This is a separate regional source, not a merged US/UK chart. The page identifies UK English/locale and provides the same size labels and Metric values as the US page. Both regions are retained independently below.
- **Uniqlo US size-chart entry points** — [women chart route](https://www.uniqlo.com/us/en/size/sizechart.html?path=women) and [men chart route](https://www.uniqlo.com/us/en/size/sizechart.html?path=men). Both official URLs were attempted on 2026-12-08, but returned access/transport failures (403 in direct retrieval; timeout in the page fetcher). Their exact chart tables and category tabs were therefore not visible and are **not verified**.
- **Adidas US size charts** — [official help page](https://www.adidas.com/us/help/size_charts); the UK-domain equivalent [official help page](https://www.adidas.co.uk/help/size_charts) was also attempted. The US and UK pages returned 403 in retrieval on 2026-12-08. The exact chart tables could not be inspected, so no Adidas values are treated as verified.
- Nike route checks for [men's tops](https://www.nike.com/size-fit/mens-tops-alpha), [men's bottoms](https://www.nike.com/size-fit/mens-bottoms-alpha), [women's dresses](https://www.nike.com/size-fit/womens-dresses), and [unisex shoes](https://www.nike.com/size-fit/unisex-shoes) returned 404 on 2026-12-08. These checks do not prove that Nike has no chart at another official URL; they mean no exact chart was verified for those slices here.

### Inferences

- The verified Nike rows are suitable as source-backed *body-measurement* ranges for a women's-top slice. They should not be treated as garment dimensions or generalized to men's tops, dresses, pants, or shoes.
- The US and UK Nike pages expose matching values, but they remain separate regional chart records because their official URLs/locales are distinct.

### Gaps

- Uniqlo and Adidas may provide applicable charts behind regional/category selectors or through product pages, but the official tables were inaccessible to this research pass. Their categories are marked unverified, not absent.
- No exact official table was verified for men's tops, men's pants, women's dresses, or unisex shoes for any brand in scope. Do not fill these from another gender, category, country, retailer, or generic conversion chart.

## What measurements can be mapped to the requested schema?

### Takeaway

The only verified dataset is the Nike women's tops body chart. Its official metric-toggle ranges are listed below in cm for US and UK independently.

### Cited Findings

- The Nike chart's source rows are `Bust (cm)`, `Waist (cm)`, and `Hip (cm)`. For example, the US/UK chart maps `XXS` to Bust `70–76`, Waist `54–60`, Hip `78–84` cm; `0X` maps to Bust `112–119`, Waist `101.5–108.5`, Hip `122.5–129.5` cm. See the [US chart](https://www.nike.com/size-fit/womens-tops-alpha) and the separate [UK chart](https://www.nike.com/gb/size-fit/womens-tops-alpha).
- The `chest/bust` measurement key below preserves Nike's source label **Bust** while indicating its use as the app's chest/bust dimension. Values are the chart's published metric ranges, not a conversion from the imperial table.

### Inferences

- `min` and `max` record the lower and upper endpoints shown in the official table; no midpoint or inter-size interpolation has been added.
- The published ranges overlap at some boundaries, as shown by Nike. Preserve those ranges rather than normalizing them.

### Gaps

- No verified foot-length rows in mm/cm or other supported-slice rows can be included.

### Machine-friendly CSV

The CSV columns are the requested schema. Every data row is linked to the exact official regional source. Repeated US/UK values intentionally remain separate.

```csv
brand,category,gender,region,size_label,measurement key,min,max,unit,source URL
Nike,clothing tops,women,US,XXS,chest/bust,70,76,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XXS,waist,54,60,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XXS,hip,78,84,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XS,chest/bust,76,83,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XS,waist,60,67,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XS,hip,84,91,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,S,chest/bust,83,90,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,S,waist,67,74,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,S,hip,91,98,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,M,chest/bust,90,97,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,M,waist,74,81,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,M,hip,98,105,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,L,chest/bust,97,104,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,L,waist,81,88,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,L,hip,105,112,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XL,chest/bust,104,114,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XL,waist,88,98,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XL,hip,112,120,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XXL,chest/bust,114,124,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XXL,waist,98,108,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,XXL,hip,120,128,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,0X,chest/bust,112,119,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,0X,waist,101.5,108.5,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,0X,hip,122.5,129.5,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,1X,chest/bust,119,126,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,1X,waist,108.5,115.5,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,1X,hip,129.5,136.5,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,2X,chest/bust,126,133,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,2X,waist,115.5,124,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,2X,hip,136.5,145,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,3X,chest/bust,133,140,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,3X,waist,124,134,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,3X,hip,145,155,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,4X,chest/bust,140,147,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,4X,waist,134,144,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,US,4X,hip,155,165,cm,https://www.nike.com/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XXS,chest/bust,70,76,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XXS,waist,54,60,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XXS,hip,78,84,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XS,chest/bust,76,83,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XS,waist,60,67,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XS,hip,84,91,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,S,chest/bust,83,90,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,S,waist,67,74,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,S,hip,91,98,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,M,chest/bust,90,97,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,M,waist,74,81,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,M,hip,98,105,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,L,chest/bust,97,104,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,L,waist,81,88,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,L,hip,105,112,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XL,chest/bust,104,114,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XL,waist,88,98,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XL,hip,112,120,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XXL,chest/bust,114,124,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XXL,waist,98,108,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,XXL,hip,120,128,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,0X,chest/bust,112,119,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,0X,waist,101.5,108.5,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,0X,hip,122.5,129.5,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,1X,chest/bust,119,126,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,1X,waist,108.5,115.5,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,1X,hip,129.5,136.5,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,2X,chest/bust,126,133,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,2X,waist,115.5,124,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,2X,hip,136.5,145,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,3X,chest/bust,133,140,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,3X,waist,124,134,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,3X,hip,145,155,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,4X,chest/bust,140,147,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,4X,waist,134,144,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
Nike,clothing tops,women,UK,4X,hip,155,165,cm,https://www.nike.com/gb/size-fit/womens-tops-alpha
```

## Which requested slices remain unavailable or ambiguous?

### Takeaway

The requested slice inventory below distinguishes a verified chart from an inaccessible or unlocated source. “Not verified” is not a claim that the brand does not publish that chart.

### Cited Findings

| Brand | Category | Gender | Region checked | Status | Evidence / official URL |
|---|---|---|---|---|---|
| Uniqlo | Clothing tops | Men | US | Not verified — chart table inaccessible | [Men size-chart route](https://www.uniqlo.com/us/en/size/sizechart.html?path=men); returned access failure |
| Uniqlo | Clothing tops | Women | US | Not verified — chart table inaccessible | [Women size-chart route](https://www.uniqlo.com/us/en/size/sizechart.html?path=women); returned access failure |
| Uniqlo | Pants | Men | US | Not verified — category table inaccessible | Official [men size-chart route](https://www.uniqlo.com/us/en/size/sizechart.html?path=men) could not be inspected |
| Uniqlo | Dresses | Women | US | Not verified — category table inaccessible | Official [women size-chart route](https://www.uniqlo.com/us/en/size/sizechart.html?path=women) could not be inspected |
| Uniqlo | Shoes | Unisex | US | Not verified — category table inaccessible | Official size-chart entry points were inaccessible; no unisex footwear table visible |
| Nike | Clothing tops | Men | US | Not verified — candidate URL returned 404 | [Men tops candidate](https://www.nike.com/size-fit/mens-tops-alpha) |
| Nike | Clothing tops | Women | US / UK | Verified | [US chart](https://www.nike.com/size-fit/womens-tops-alpha); [UK chart](https://www.nike.com/gb/size-fit/womens-tops-alpha) |
| Nike | Pants | Men | US | Not verified — candidate URLs returned 404 | [Men bottoms candidate](https://www.nike.com/size-fit/mens-bottoms-alpha); [men pants candidate](https://www.nike.com/size-fit/mens-pants-alpha) |
| Nike | Dresses | Women | US | Not verified — candidate URLs returned 404 | [Women dresses candidate](https://www.nike.com/size-fit/womens-dresses); [alpha candidate](https://www.nike.com/size-fit/womens-dresses-alpha) |
| Nike | Shoes | Unisex | US | Not verified — candidate URL returned 404 | [Unisex shoes candidate](https://www.nike.com/size-fit/unisex-shoes) |
| Adidas | Clothing tops | Men | US | Not verified — official chart page blocked | [Adidas US size charts](https://www.adidas.com/us/help/size_charts) returned 403 |
| Adidas | Clothing tops | Women | US | Not verified — official chart page blocked | [Adidas US size charts](https://www.adidas.com/us/help/size_charts) returned 403 |
| Adidas | Pants | Men | US | Not verified — official chart page blocked | [Adidas US size charts](https://www.adidas.com/us/help/size_charts) returned 403 |
| Adidas | Dresses | Women | US | Not verified — official chart page blocked | [Adidas US size charts](https://www.adidas.com/us/help/size_charts) returned 403 |
| Adidas | Shoes | Unisex | US | Not verified — official chart page blocked | [Adidas US size charts](https://www.adidas.com/us/help/size_charts) returned 403 |

### Inferences

- Keep all cells for unverified slices empty in any seed import until an official chart's exact labels, measurement basis, and regional table have been inspected.
- Nike's verified women's-top body chart is category-specific. A women's bottoms chart, if used elsewhere, is not a substitute for the requested men's pants slice; likewise, separate men's/women's shoe charts should not be combined into an inferred unisex chart.

### Gaps

- The Uniqlo category selectors and Adidas size-chart tables need a follow-up check from a browser/session that can render those official sites.
- For Nike, a 404 at a candidate page path is not definitive evidence of chart absence. Search or product-specific official chart links may reveal different canonical URLs.
- No regional variants beyond Nike US and UK were verified. Do not treat missing regions in this note as proof the brands lack them.
