
# Public Source Verification – SpendOptix Inventory Audit

Research date: 13 December 2026

## 1. JioHotstar

Rows: 1 and 2

Official sources:
- https://ads.hotstar.com/advertising-service-terms-for-entitlements-purchased-through-authorised-resellers/
- https://ads.hotstar.com/frequently-asked-questions/

Findings:
- JioHotstar recognises authorised resellers, including supply-side and demand-side partners with direct or programmatic integrations.
- Its advertising platform supports display and video formats.
- Pre-roll video advertising is supported on mobile and CTV.
- The public documentation does not identify the specific reseller responsible for the inventory in this dataset.

Data requiring verification:
- Reach figures of 330M and 130.4M.
- Floor CPMs of ₹218 and ₹260.
- Seller identity, deal ID, geography and measurement methodology.

Recommendation:
Keep mobile OTT and CTV as separate inventory records. Add seller and deal information before treating the records as confirmed purchasable inventory.

## 2. Netflix

Row: 5

Official source:
- https://storage.googleapis.com/support-kms-prod/TC4imDtUxjIv1DhuEyXdFWsI1NyAZqwxR7Y6

Findings:
- Google's DV360 documentation confirms Netflix inventory can be activated through programmatic deals.
- Supported deal types include Programmatic Guaranteed and private marketplace deals.
- The documented local advertising markets do not list India.
- Export buying is described as available in all regions, but this does not independently establish domestic Indian inventory availability.

Data requiring verification:
- Whether the 30M reach represents India or export buying.
- The ₹650 floor CPM.
- The relevant seller, deal ID and eligible geography.

Recommendation:
Do not mark the row as confirmed Indian CTV inventory until the market, deal and seller are verified.

## 3. Way2News

Rows: 12 and 13

Official source:
- https://www.way2news.com/terms.html

Findings:
- The official terms identify Way2News Private Limited as the operator of its website and mobile application.
- The terms confirm advertising on the mobile application.
- Listed advertising formats include pop-ups, scrolls, tickers, buttons, paid links and banners.
- The source does not establish that the app's inventory is programmatically available through a specific seller.
- The `App, OTT` environment and `Video` media classification in row 13 remain unverified.

Data requiring verification:
- App-ads.txt and authorised seller declarations.
- Programmatic seller and deal availability.
- Whether the video classification is accurate.

Recommendation:
Keep the app record separate from the website. Flag row 13 for format and environment verification rather than assuming it is OTT video inventory.

## 4. Verification limitations

- ads.txt and app-ads.txt identify authorised sellers; they do not by themselves prove that a particular deal is active or available in DV360.
- sellers.json can help identify seller entities and relationships.
- A public advertising page proves that advertising is offered, not that every listed CPM or reach figure is accurate.
- All reach, CPM and deal availability claims should be supported by dated, market-specific evidence.

## 5. References

- Google Ad Manager – ads.txt and app-ads.txt:
  https://support.google.com/admanager/answer/7441288
- Google Display & Video 360 – Authorized Digital Sellers:
  https://support.google.com/displayvideo/answer/7509551
- IAB Tech Lab – ads.txt:
  https://iabtechlab.com/ads.txt/
