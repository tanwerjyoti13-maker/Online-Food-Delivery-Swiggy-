# Chart Specification

Palette for all charts: the Okabe-Ito colour-blind-friendly set (blue #0072B2 for recommended cuisines, grey #999999 for the rest, orange #E69F00 for highlights). No rainbow scales. A bar's length must be proportional to its value, so the lie factor (size of the effect shown in the graphic divided by size of the effect in the data) stays at 1.

## Chart 1: Which cuisines score best?

- **Question:** Which cuisines rank highest on the investment score?
- **Type and rule:** Horizontal bar chart. Rule: comparison, because it compares one number across 12 categories.
- **Axes:** Vertical axis: cuisine (category), sorted by score, highest at the top. Horizontal axis: investment score (z-score points, no other unit).
- **Baseline:** Zero. A score of zero means an average cuisine, so bars to the right are above average and bars to the left are below. A truncated axis would make small gaps look large and push the lie factor above 1.
- **Colour:** Hue for category: blue for the three picks (Biryani, South Indian, Mughlai), grey for the other nine. Orange marks Biryani only, as the one pick stable under all weight sets.
- **Values (outputs/part_c_scores.csv):**

| cuisine | score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Chart 2: Do cuisines with high ratings also get high orders?

- **Question:** How do rating and orders per restaurant relate across cuisines, and how many restaurants does each have?
- **Type and rule:** Bubble scatter plot. Rule: relationship, because it shows how two numeric variables move together.
- **Axes:** Horizontal axis: mean rating (stars, 1 to 5 scale, axis from 3.5 to 4.7). Vertical axis: mean monthly orders per restaurant (orders per restaurant per month). Bubble area: number of restaurants.
- **Baseline:** Zero is not required on the horizontal axis of a scatter plot, because position and not length carries the value, so the rating axis starts at 3.5 to spread the points. The vertical axis starts at zero so that heights stay in proportion. The cut axis must be labelled so that it does not exaggerate the spread.
- **Colour:** Saturation for ordered magnitude: a single blue hue, darker for a higher score. Picks have a thick outline. Hue is not used for categories here.
- **Values (outputs/part_b_cuisine_table.csv):**

| cuisine | mean_rating | mean_orders | restaurants |
|---|---|---|---|
| North Indian | 4.0635 | 508.3802 | 192 |
| Fast Food | 3.8124 | 465.7677 | 155 |
| Biryani | 4.1004 | 590.3534 | 116 |
| South Indian | 4.1838 | 442.5410 | 122 |
| Chinese | 3.8902 | 380.2979 | 141 |
| Pizza | 4.0125 | 332.1134 | 97 |
| Mughlai | 4.2032 | 332.2267 | 75 |
| Desserts | 4.5202 | 219.3750 | 96 |
| Street Food | 3.9636 | 282.4583 | 72 |
| Bakery | 4.3551 | 242.1571 | 70 |
| Continental | 4.0751 | 160.9846 | 65 |
| Healthy Bowls | 4.2581 | 150.2679 | 56 |

## Chart 3: Do pricier restaurants get more orders?

- **Question:** How do mean orders per restaurant change across price tiers?
- **Type and rule:** Vertical bar chart. Rule: comparison, because it compares one number across four ordered categories.
- **Axes:** Horizontal axis: price tier (Budget below INR 300, Mid INR 300 to 599, Premium INR 600 to 999, Luxe INR 1000 or more, for two people), in price order. Vertical axis: mean monthly orders per restaurant (orders per restaurant per month).
- **Baseline:** Zero. Bars encode value by length, so a truncated axis would make Luxe look many times smaller than it is and give a lie factor above 1.
- **Colour:** Saturation for ordered magnitude: one blue hue that gets darker from Budget to Luxe because the tiers are ordered by price. Hue is not used for categories.
- **Values (outputs/part_b_tier_table.csv):**

| price_tier | mean_orders | restaurants |
|---|---|---|
| Mid | 433.1409 | 582 |
| Budget | 361.4941 | 427 |
| Premium | 325.3695 | 203 |
| Luxe | 172.4222 | 45 |

## Dashboard layout

The three charts sit in a tiled layout (fixed, non-overlapping panels): the score ranking (Chart 1) on the left as the main panel, with the bubble scatter (Chart 2) and the price-tier bars (Chart 3) stacked on the right, so the reader sees the decision first and the evidence beside it. Chart 1 acts as the filter for the others: clicking a cuisine highlights its bubble in Chart 2 and shows that cuisine's mean orders by price tier in Chart 3, for the cuisine-and-tier cells with at least 10 restaurants. The reader also gets a weight-set filter (base, demand, quality, headroom) that re-ranks Chart 1, so the stability of the picks is visible directly.
