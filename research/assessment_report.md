# SpendOptix Inventory Audit Assessment

## Executive summary

The supplied inventory contains 10 sample items across 7 categories and 5 regions.
Three items are below their configured reorder level. The highest-cost reorder
candidates should be reviewed first, subject to confirmed demand and lead time.

## Findings

| Priority | Finding | Evidence | Recommended action |
|---|---|---|---|
| High | Reorder risk | Noise-Canceling Headset, External SSD 1TB, and Webcam are below reorder level | Confirm demand and supplier lead times before purchase |
| Medium | Cost concentration | 27-inch Monitor and Noise-Canceling Headset have the highest unit costs | Obtain quotes or validate contract pricing |
| Medium | Supplier concentration | PixelTrade supplies 27-inch Monitors and Webcams; Northstar Supply supplies Mice and Docks | Maintain a second approved supplier for critical categories |
| Low | Access governance | Audience rows include restricted and internal segments | Review access periodically and retain least-privilege principles |

## Inventory observations
# SpendOptix – Inventory Audit & Product Assessment

**Prepared:** 13 December 2026  
**Project:** Inventory Data Quality Audit and Planner Search

## 1. Executive Summary

The objective of this assessment is to evaluate the reliability of advertising inventory data and improve how media planners discover suitable inventory.

The supplied dataset contains 16 inventory records across mobile OTT, CTV, web and app environments. A Python and Pandas audit identified classification inconsistencies, unverified commercial information, missing measurement details and potential publisher identity overlaps.

The audit preserves all original records while adding standardized fields and verification flags. No inventory has been removed merely because its identity or classification requires further review.

## 2. Data Quality Audit – Top Five Issues

| Priority | Issue | Potential business impact |
|---|---|---|
| 1 | Seller authorization and deal availability are not provided | Planners may select inventory they cannot purchase |
| 2 | Reach figures lack source, date and measurement methodology | Campaign forecasts may be misleading |
| 3 | Mixed environment labels such as `App, OTT` | Search filters may return incorrect results |
| 4 | Related publisher properties lack canonical identifiers | Duplicate or overlapping inventory may be mistaken for separate supply |
| 5 | CPM values lack supporting deal and market details | Planners cannot reliably compare commercial offers |

### Audience Data Validation

- Gender distribution: 62% male and 38% female (100%).
- Age distribution: totals 100%.
- Household income distribution: totals 101%.

The 101% income total is flagged as a possible rounding discrepancy. Original values are retained rather than silently adjusted.

The audience data also lacks a gender-by-age cross-tabulation, geography, sample size, methodology and measurement date.

## 3. Cleaning and Validation Approach

Python and Pandas were used to inspect the dataset and validate its structure.

The cleaning process:

- Preserves all 16 original inventory records.
- Standardizes environment labels into an additional field.
- Flags two ambiguous `App, OTT` records for review.
- Retains original reach, CPM and language values.
- Adds publisher identity, reach and commercial verification fields.

**Output:** `data/cleaned_inventory.csv` (16 rows, 13 columns).

## 4. Public Source Verification

Three publishers were investigated using publicly available documentation.

**JioHotstar:** Official advertising documentation supports advertising formats and authorised reseller arrangements. Specific seller identity, listed reach and CPM values still require verification.

**Netflix:** Google DV360 documentation confirms programmatic deal activation. However, the supplied row's Indian market applicability, 30M reach and ₹650 CPM are not independently established.

**Way2News:** Official terms identify its app and website and describe app advertising. The specific programmatic seller and the `App, OTT` video classification remain unverified.

Public advertising documentation does not by itself establish that a specific deal is currently available for purchase.

## 5. Product Thinking – Planner Search

**Example query:** Hindi news, mobile, Uttar Pradesh, women aged 25–34, floor CPM below ₹100.

Dainik Bhaskar App (₹60 CPM) and NDTV App (₹80 CPM) are potential matches based on their listed language, platform and price.

Neither should be presented as a confirmed match because the dataset does not establish Uttar Pradesh availability or the women aged 25–34 audience segment.

Recommended ranking order:

1. Language and content-category relevance.
2. Device and geographic availability.
3. Verified age and gender audience match.
4. Confirmed seller authorization and deal availability.
5. CPM among otherwise comparable results.
6. Data freshness and confidence.

The interface should distinguish exact matches from partial matches and show unavailable information instead of making assumptions.

## 6. Recommendations

1. Introduce canonical publisher and property identifiers.
2. Maintain standardized platform, environment and media-type taxonomies.
3. Require dated reach figures with measurement methodology.
4. Store seller authorization, deal ID, market and availability status.
5. Collect audience data by geography, age and gender together.
6. Display verification status and data freshness in planner search.

## 7. Tools and AI Disclosure

**Tools used:** Python, Pandas, CSV, VS Code and publicly available publisher and platform documentation.

**AI assistance:** ChatGPT was used to assist with structuring the audit, reviewing findings and drafting documentation. Code and outputs were reviewed and executed locally.

## 8. Conclusion

Reliable inventory discovery requires more than a publisher name, reach figure and CPM. Standardized classifications, transparent measurement, verified sellers and accurate audience data are essential to building planner trust. The proposed audit and search improvements provide a foundation for more dependable inventory decisions in SpendOptix.
| Item | Stock | Reorder level | Gap | Unit cost |
|---|---:|---:|---:|---:|
| 27-inch Monitor | 22 | 20 | No gap | $235.00 |
| External SSD 1TB | 19 | 25 | 6 | $98.00 |
| Noise-Canceling Headset | 8 | 15 | 7 | $129.99 |
| Webcam | 11 | 18 | 7 | $71.20 |

The 27-inch Monitor is at or above reorder level; `stock_qty < reorder_level`
does not classify it as below threshold.

## Audience observations

The audit designates Procurement, Finance Operations, and Inventory Analysts as
high-priority audiences. Restricted or internal access should be granted only to
authorized roles with a documented business need.

## Data quality

- Inventory IDs are unique in the cleaned extract.
- Numeric fields are validated and costs use two decimal places.
- The cleaner skips blank, duplicate, malformed, or invalid rows.
- No transaction history is available for demand forecasting.

## Final recommendation

Use the cleaned inventory for the next planning cycle, validate unit costs and
stock counts against operational systems, and add lead time plus recent demand
before creating purchase orders.
