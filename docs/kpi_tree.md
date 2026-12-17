# KPI Tree

## North Star: monthly orders across Tier-1 listings

- **Metric:** `total_monthly_orders` = sum of `monthly_orders` over the Tier-1 rows after cleaning
- **Value:** 480255 (`outputs/part_a_results.txt`)
- **Owner:** Head of Growth

## Influencing metrics

The North Star is the number of listed restaurants times the average orders per restaurant:

`total_monthly_orders = tier1_rows x mean_monthly_orders = 1257 x 382.0644 = 480254.95`, which rounds to 480255. The only difference is that the two printed factors are rounded to 4 decimals.

| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Tier-1 listings | `tier1_rows` | 1257 | More listed restaurants in the eight Tier-1 cities add more orders, at constant orders per restaurant. | City Supply / Onboarding Lead |
| Average orders per restaurant | `mean_monthly_orders` | 382.0644 | Each restaurant that gets more orders per month raises the total without needing any new listing. | Marketplace Demand Lead |
| Tier-1 coverage | `tier1_rows / rows_after_dedupe` = 1257 / 1620 | 0.7759 | A larger share of the catalogue sitting in Tier-1 cities means more of the listings count toward the North Star. | Regional Expansion Manager |
| Budget and Mid share | `(tier_Budget + tier_Mid) / tier1_rows` = (427 + 582) / 1257 | 0.8027 | Low-price restaurants are most of the base, so converting them to orders drives most of the total. | Pricing and Offers Manager |

## Guardrails

| Guardrail | Formula / column | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Average rating | `mean_rating_clean` | 4.0872 | Chasing more orders through discounts or fast onboarding can bring in weaker restaurants or rushed service, which lowers ratings. | Customer Experience Lead |
| Chain share | `chain_restaurants / tier1_rows` = 245 / 1257 | 0.1949 | Chains order and list in volume, so a push for volume can crowd out independent restaurants and narrow choice. | Restaurant Partnerships Manager |
| Blank-rating share | `blank_rating / rows_after_dedupe` = 109 / 1620 | 0.0673 | Rapid onboarding adds many new restaurants with no rating yet, so more of the catalogue is unrated and harder for customers to trust. | Data Quality Owner |

## Descriptive, predictive or prescriptive?

This tree is **descriptive**: it states what happened in the current Tier-1 data and how the North Star is built from its parts. Part C adds analysis on top of it (statistical tests and regression) so that it can explain which factors are linked to orders and move toward predictive and prescriptive use.
