# Data Dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Identifier of the restaurant listing | Text or integer ID, one per listing | Data Engineering | The 45 exact duplicate rows carry the same ID as their original, so counting IDs before de-duplicating overstates listings. |
| restaurants_raw.csv | restaurant_name | Name of the restaurant | Free text | City Supply / Onboarding | Chain outlets can share one name across cities, so the name is not a unique key; use `restaurant_id`. |
| restaurants_raw.csv | city | City where the restaurant is listed | 12 standard cities after cleaning (8 Tier-1, 4 Tier-2) | Regional Expansion | Same city written in many ways: 24 distinct spellings before cleaning (case, spaces, old names such as Bangalore, Bombay) against 12 after. |
| restaurants_raw.csv | cuisine | Main cuisine served | 12 standard cuisines after cleaning | Menu and Catalogue | Inconsistent labels: 21 distinct spellings before cleaning (case, spaces, hyphens, "fastfood") against 12 after. |
| restaurants_raw.csv | price_for_two | Typical cost of a meal for two | Whole currency units (assumed rupees); valid range up to 3000 | Pricing and Offers | 13 impossible values above 3000, replaced by the valid median (370). |
| restaurants_raw.csv | rating | Average customer rating | 0 to 5 | Customer Experience | 109 blank cells (filled with the observed mean 4.0911) and 14 impossible values above 5 (replaced by the valid median 4.1000). |
| restaurants_raw.csv | rating_count | Number of customer ratings behind the rating | Whole number, 0 or more | Customer Experience | Not cleaned here; a rating based on very few ratings is unreliable, and averaging `rating` without weighting by this count treats all restaurants equally. |
| restaurants_raw.csv | monthly_orders | Orders received by the restaurant in a month | Whole number, 0 or more | Marketplace Demand | 13 negative values, which are impossible and were replaced by the valid median (278). |
| restaurants_raw.csv | is_chain | Whether the restaurant belongs to a chain | Raw: Yes / No (plus messy variants); clean: 1 or 0 | Restaurant Partnerships | [N] de-duplicated rows hold something other than exactly Yes or No, which would be silently mis-coded if read as-is. |
