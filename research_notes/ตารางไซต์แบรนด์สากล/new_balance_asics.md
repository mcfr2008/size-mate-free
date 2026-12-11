# New Balance and ASICS official size-chart research

Access date: **2026-12-08**. No publication/update date was displayed on the inspected chart pages. The cited pages are brand-owned official sites; the exact tables were visible in the official pages when accessed.

## Sources and interpretation

| Brand | Official chart title / market | Source URL | Verified coverage and notes |
|---|---|---|---|
| New Balance | “Apparel Sizing” / US | https://www.newbalance.com/sizechart-apparel.html | Separate “Men’s Apparel Sizing” and “Womens’s Apparel Sizing” tables give Chest, Waist, Seat ranges. Adult table headings do not identify units. Men’s tops/bottoms fit-guide sections appear on the same page; women’s tops/bottoms fit-guide sections also appear. |
| New Balance | “Size Guide” / US; “Men’s/Unisex” footwear table | https://www.newbalance.com/size-guide.html | The table labels “Men’s US Size,” “Women’s US Size,” “Length (cm),” “Length (in),” “UK size,” and “EU size.” Foot length is a point mapping, not a min–max range. The US women sizes are equivalents in the Men’s/Unisex chart, not evidence of a separate women’s chart. |
| ASICS | “ASICS Size Guide” / US | https://www.asics.com/us/en-us/aligned-size-charts/ | “Men’s Bottoms Size Guide” and “Women’s Bottoms Size Guide” were visible. Values are explicitly inches (″). Converted to cm below using 1 in = 2.54 cm. Clothing view did not show a tops table. |
| ASICS | “ASICS Size Charts and Fit Guides” / UK | https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/ | Clothing view showed Men’s Tops, Men’s Bottoms, Women’s Tops and Women’s Bottoms. Main adult clothing tables omit units in their visible headings. The Women’s Tops table calls the chest measure “Bust.” Separate shoe charts are gendered; no unisex shoe table was visible. |

### Unit and category caveats

- **New Balance adult apparel:** the official US adult tables list numeric ranges without a unit label. The values resemble inches, but that is not stated by the chart, so the CSV preserves the exact numbers and uses `not stated in adult chart`; do not treat these as verified cm or convert them without confirming units with New Balance. The “Seat” field is retained as charted rather than silently renamed hip.
- **ASICS UK clothing:** adult apparel table values are numeric body-size ranges; the page’s measuring directions establish these are body measurements, but the headings do not state units. The UK market/scale suggests metric, but this research does not assert cm where the chart itself does not. CSV unit is therefore `not stated in adult chart`. Do not load as verified cm until unit is confirmed. (A separate Women’s Bra’s table explicitly labels some measures “(cm)”; that does not label the adult tops/bottoms tables.)
- **ASICS US clothing:** the source uses inch marks after the ranges. The CSV gives converted cm values to 2 decimal places; originals are explicit inch ranges in the source. These are body measurements, based on the chart’s waist/hip measuring instructions.
- A chart for generic women’s apparel or bottoms is not treated as an official **dress** chart. No New Balance or ASICS women’s dress-specific measurement table was verified.
- ASICS shoe charts are headed Men’s Shoes Size Chart and Women’s Shoes Size Chart respectively, not unisex; neither is represented as unisex footwear below. New Balance explicitly has a Men’s/Unisex chart.
- The CSV repeats each New Balance footwear point mapping for each size-label system, preserving US Men/Unisex, US Women-equivalent, UK and EU labels separately. The source chart itself is a crosswalk, not four separate market pages.

## Machine-friendly data

`min=max` for footwear because the official chart maps each size label to one foot-length point. For body measurements, min and max are the displayed inclusive endpoints.

```csv
brand,category,gender,region,size_label,measurement_key,min,max,unit,source_url
New Balance,tops,men,US,XS,chest,33,35,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XS,waist,27,29,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,XS,waist,27,29,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XS,seat,32,34,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,XS,seat,32,34,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,S,chest,35,38,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,S,waist,29,31,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,S,waist,29,31,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,S,seat,34,37,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,S,seat,34,37,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,M,chest,38,41,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,M,waist,31,34,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,M,waist,31,34,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,M,seat,37,40,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,M,seat,37,40,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,L,chest,41,44,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,L,waist,34,37,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,L,waist,34,37,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,L,seat,40,43,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,L,seat,40,43,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XL,chest,44,48,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XL,waist,37,41,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,XL,waist,37,41,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XL,seat,43,46,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,XL,seat,43,46,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XXL,chest,48,53,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XXL,waist,41,46,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,XXL,waist,41,46,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,XXL,seat,46,50,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,XXL,seat,46,50,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,3XL,chest,53,57,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,3XL,waist,46,50,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,3XL,waist,46,50,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,men,US,3XL,seat,50,54,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,pants,men,US,3XL,seat,50,54,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XS (0-2),chest,30,32,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XS (0-2),waist,24,26,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XS (0-2),seat,33,35,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,S (4-6),chest,32,35,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,S (4-6),waist,26,28,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,S (4-6),seat,35,38,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,M (8-10),chest,35,37,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,M (8-10),waist,28,31,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,M (8-10),seat,38,40,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,L (12-14),chest,37,40,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,L (12-14),waist,31,34,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,L (12-14),seat,40,43,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XL (16-18),chest,40,44,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XL (16-18),waist,34,38,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XL (16-18),seat,43,47,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XXL (20-22),chest,44,47,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XXL (20-22),waist,38,42,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,tops,women,US,XXL (20-22),seat,47,50,not stated in adult chart,https://www.newbalance.com/sizechart-apparel.html
New Balance,shoes,unisex,US (men/unisex),2.5,foot_length,20.5,20.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),4,foot_length,20.5,20.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,2,foot_length,20.5,20.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,34,foot_length,20.5,20.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),3,foot_length,21,21,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),4.5,foot_length,21,21,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,2.5,foot_length,21,21,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,35,foot_length,21,21,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),3.5,foot_length,21.5,21.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),5,foot_length,21.5,21.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,3,foot_length,21.5,21.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,35.5,foot_length,21.5,21.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),4,foot_length,22,22,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),5.5,foot_length,22,22,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,3.5,foot_length,22,22,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,36,foot_length,22,22,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),4.5,foot_length,22.5,22.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),6,foot_length,22.5,22.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,4,foot_length,22.5,22.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,37,foot_length,22.5,22.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),5,foot_length,23,23,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),6.5,foot_length,23,23,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,4.5,foot_length,23,23,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,37.5,foot_length,23,23,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),5.5,foot_length,23.5,23.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),7,foot_length,23.5,23.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,5,foot_length,23.5,23.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,38,foot_length,23.5,23.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),6,foot_length,24,24,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),7.5,foot_length,24,24,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,5.5,foot_length,24,24,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,38.5,foot_length,24,24,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),6.5,foot_length,24.5,24.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),8,foot_length,24.5,24.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,6,foot_length,24.5,24.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,39.5,foot_length,24.5,24.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),7,foot_length,25,25,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),8.5,foot_length,25,25,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,6.5,foot_length,25,25,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,40,foot_length,25,25,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),7.5,foot_length,25.5,25.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),9,foot_length,25.5,25.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,7,foot_length,25.5,25.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,40.5,foot_length,25.5,25.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),8,foot_length,26,26,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),9.5,foot_length,26,26,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,7.5,foot_length,26,26,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,41.5,foot_length,26,26,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),8.5,foot_length,26.5,26.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),10,foot_length,26.5,26.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,8,foot_length,26.5,26.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,42,foot_length,26.5,26.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),9,foot_length,27,27,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),10.5,foot_length,27,27,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,8.5,foot_length,27,27,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,42.5,foot_length,27,27,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),9.5,foot_length,27.5,27.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),11,foot_length,27.5,27.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,9,foot_length,27.5,27.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,43,foot_length,27.5,27.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),10,foot_length,28,28,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),11.5,foot_length,28,28,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,9.5,foot_length,28,28,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,44,foot_length,28,28,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),10.5,foot_length,28.5,28.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),12,foot_length,28.5,28.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,10,foot_length,28.5,28.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,44.5,foot_length,28.5,28.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),11,foot_length,29,29,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),12.5,foot_length,29,29,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,10.5,foot_length,29,29,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,45,foot_length,29,29,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),11.5,foot_length,29.5,29.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),13,foot_length,29.5,29.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,11,foot_length,29.5,29.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,45.5,foot_length,29.5,29.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),12,foot_length,30,30,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),13.5,foot_length,30,30,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,11.5,foot_length,30,30,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,46.5,foot_length,30,30,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),12.5,foot_length,30.5,30.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),14,foot_length,30.5,30.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,12,foot_length,30.5,30.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,47,foot_length,30.5,30.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),13,foot_length,31,31,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),14.5,foot_length,31,31,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,12.5,foot_length,31,31,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,47.5,foot_length,31,31,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),13.5,foot_length,31.5,31.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),15,foot_length,31.5,31.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,13,foot_length,31.5,31.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,48.5,foot_length,31.5,31.5,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),14,foot_length,32,32,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),15.5,foot_length,32,32,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,13.5,foot_length,32,32,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,49,foot_length,32,32,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),15,foot_length,33,33,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),16.5,foot_length,33,33,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,14.5,foot_length,33,33,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,50,foot_length,33,33,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),16,foot_length,34,34,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),17.5,foot_length,34,34,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,15.5,foot_length,34,34,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,51,foot_length,34,34,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),17,foot_length,35,35,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),18.5,foot_length,35,35,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,16.5,foot_length,35,35,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,52,foot_length,35,35,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),18,foot_length,36,36,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (women equivalent in men/unisex chart),19.5,foot_length,36,36,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,17.5,foot_length,36,36,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,53,foot_length,36,36,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),19,foot_length,37,37,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,18.5,foot_length,37,37,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,54,foot_length,37,37,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,US (men/unisex),20,foot_length,38,38,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,UK,19.5,foot_length,38,38,cm,https://www.newbalance.com/size-guide.html
New Balance,shoes,unisex,EU,55,foot_length,38,38,cm,https://www.newbalance.com/size-guide.html
ASICS,tops,men,UK,S,chest,88,96,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,S,waist,75,83,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,S,hips,87,95,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,M,chest,96,104,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,M,waist,83,91,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,M,hips,95,103,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,L,chest,104,113,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,L,waist,91,100,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,L,hips,103,111,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,XL,chest,113,124,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,XL,waist,100,111,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,XL,hips,111,119,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,2XL,chest,124,136,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,2XL,waist,111,123,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,2XL,hips,119,128,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,3XL,chest,136,148,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,3XL,waist,123,135,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,men,UK,3XL,hips,128,138,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,S,waist,75,83,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,S,hips,87,95,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,M,waist,83,91,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,M,hips,95,103,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,L,waist,91,100,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,L,hips,103,111,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,XL,waist,100,111,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,XL,hips,111,119,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,2XL,waist,111,123,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,2XL,hips,119,128,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,3XL,waist,123,135,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,UK,3XL,hips,128,138,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,XS,bust,75,82,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,XS,waist,58,65,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,XS,hips,82,89,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,S,bust,82,89,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,S,waist,65,72,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,S,hips,89,96,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,M,bust,89,96,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,M,waist,72,79,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,M,hips,96,103,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,L,bust,96,104,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,L,waist,79,87,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,L,hips,103,111,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,XL,bust,104,114,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,XL,waist,87,96,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,XL,hips,111,119,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,2XL,bust,114,124,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,2XL,waist,96,107,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,tops,women,UK,2XL,hips,119,127,not stated in adult chart,https://www.asics.com/gb/en-gb/customer-service/size-fit-guide/
ASICS,pants,men,US,XS,waist,67.31,74.93,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,XS,hip,78.74,87.63,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,S,waist,74.93,82.55,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,S,hip,87.63,95.25,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,M,waist,82.55,91.44,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,M,hip,95.25,102.87,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,L,waist,91.44,100.33,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,L,hip,102.87,110.49,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,XL,waist,100.33,110.49,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,XL,hip,110.49,119.38,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,2XL,waist,110.49,123.19,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,2XL,hip,119.38,128.27,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,3XL,waist,123.19,134.62,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,men,US,3XL,hip,128.27,138.43,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,2XS,waist,52.07,58.42,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,2XS,hip,76.20,82.55,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,XS,waist,58.42,64.77,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,XS,hip,82.55,88.90,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,S,waist,64.77,72.39,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,S,hip,88.90,96.52,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,M,waist,72.39,78.74,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,M,hip,96.52,102.87,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,L,waist,78.74,87.63,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,L,hip,102.87,110.49,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,XL,waist,87.63,96.52,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,XL,hip,110.49,119.38,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,2XL,waist,96.52,106.68,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
ASICS,pants,women,US,2XL,hip,119.38,127.00,cm (converted from in),https://www.asics.com/us/en-us/aligned-size-charts/
```

## Requested slice availability

| Brand | Slice | Status |
|---|---|---|
| New Balance | Men’s tops | Covered by US Men’s Apparel Sizing + tops fit guide; measurement units unresolved. |
| New Balance | Women’s tops | Covered by US Women’s Apparel Sizing + tops fit guide; measurement units unresolved. |
| New Balance | Men’s pants | Waist and Seat rows are in the Men’s Apparel Sizing table and bottoms fit guide; measurement units unresolved. |
| New Balance | Women’s dresses | No dress-specific chart verified; do not infer from generic apparel sizing. |
| New Balance | Unisex shoes | Covered by US Men’s/Unisex chart with foot-length point mappings in cm; US, UK and EU labels kept separate. |
| ASICS | Men’s tops | UK page chart covered; units omitted in chart. US page’s clothing view did not show tops. |
| ASICS | Women’s tops | UK page chart covered; units omitted in chart; Bust is the chart’s exact field name. US page’s clothing view did not show tops. |
| ASICS | Men’s pants | UK page chart covered with units omitted; US page chart covered in inches, with converted cm rows included. |
| ASICS | Women’s dresses | No dress-specific chart verified. Women’s bottoms is not treated as a dress chart. |
| ASICS | Unisex shoes | Unavailable: official pages inspected show separate men’s and women’s shoe charts, not a unisex chart. |

## Verification limitations

New Balance pages may return 403 to non-browser fetchers, but the brand-owned official pages and exact chart tables were rendered and inspected in the browser. ASICS chart content is interactive by gender and product type; the cited URLs open the official guide, and the relevant tables were visible after selecting the relevant gender/product type.
