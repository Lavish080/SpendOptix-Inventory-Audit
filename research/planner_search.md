
# Planner Search – SpendOptix

## 1. Planner's requirement

Search criteria:

- Content category: Hindi news
- Device: Mobile
- Geography: Uttar Pradesh
- Audience: Women aged 25–34
- Maximum floor CPM: Below ₹100

The platform should prioritize inventory that matches all five conditions. It should not show an inventory item as a confirmed match when audience, geography or device information is missing.

## 2. Potential inventory matches

Based on the supplied dataset:

| Inventory | Platform | Language | Floor CPM | Initial assessment |
|---|---|---|---:|---|
| Dainik Bhaskar | App | Hindi | ₹60 | Strong potential match |
| NDTV | App | English, Hindi | ₹80 | Potential match |
| Way2News | App | Telugu | ₹60 | Language mismatch |
| Zee News | App | Punjabi | ₹60 | Language mismatch |
| sarkariresult.com | Web | Hindi | ₹60 | Category and device mismatch |
| bhaskar.com | Web | Marathi | ₹60 | Language and device mismatch |

Important: Dainik Bhaskar and NDTV are potential matches based on the available inventory fields. Neither can be confirmed as a complete match because Uttar Pradesh availability and women aged 25–34 audience data are missing.

## 3. How search results should be ranked

I would use the following ranking logic:

1. Exact language and content-category match.
2. Exact device and geography availability.
3. Verified audience match, including gender and age.
4. Confirmed programmatic availability and authorised seller.
5. Lower floor CPM among otherwise comparable inventory.
6. Data freshness and confidence level.

A cheaper CPM should not automatically make an inventory item rank first if it does not match the campaign audience.

## 4. Data gaps identified

The current dataset does not provide:

- State-level reach or availability, including Uttar Pradesh.
- Audience distribution by gender and age together.
- Mobile operating system or app/web environment details.
- Publisher content category and language-level content verification.
- Measurement date, methodology and unique reach definition.
- Authorised seller, deal ID and current deal availability.

The separate audience dataset provides gender and age percentages, but not a cross-tabulation. Therefore, we cannot conclude that 26% of the audience is women aged 25–34 by multiplying the female and age percentages.

## 5. Recommended product behaviour

The search interface should:

- Display exact matches separately from partial matches.
- Show missing information as "Not available" instead of assuming a match.
- Provide filters for language, content category, device, geography, audience and CPM.
- Display publisher name, app or website, floor CPM, estimated reach, seller and verification status.
- Allow planners to compare inventory and inspect the source of each data point.
- Show the last verified date for every inventory record.

## 6. Final recommendation

For this query, Dainik Bhaskar App should appear as a high-priority potential match because it is listed as a Hindi app inventory with a ₹60 floor CPM. NDTV App can appear as another potential match because it includes Hindi among its languages and has an ₹80 floor CPM.

However, both should carry a "Partial Match – Audience and Geography Unverified" label until Uttar Pradesh availability and the women 25–34 audience segment are independently verified.

This approach helps media planners make informed decisions without presenting incomplete inventory data as confirmed campaign-ready supply.
