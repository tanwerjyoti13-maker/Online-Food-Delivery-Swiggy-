# Part C Recommendation for the Category Lead

All numbers come from `outputs/part_c_results.txt`, `outputs/part_c_scores.csv` and `outputs/part_b_cuisine_table.csv`. The base score is 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants, so a cuisine with many restaurants is penalised for having less headroom.

## (a) The three cuisines to invest in

| Pick | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|
| 1. Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2. South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3. Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

I recommend more catalog investment in Biryani, South Indian and Mughlai. Biryani has the highest orders per restaurant of all twelve cuisines, South Indian combines strong orders with a high rating, and Mughlai has a high rating and the smallest restaurant count of the three, which leaves the most room for new listings.

## (b) Which picks are stable

Biryani is the only stable pick: it is in the base top three and in the top three of all three alternative weight sets (demand: Biryani; North Indian; South Indian, quality: Desserts; Bakery; Biryani, headroom: Biryani; Mughlai; Bakery). South Indian is not stable, because it stays in the top three only under the demand weights and drops out under the quality and headroom weights. Mughlai is not stable either, because it stays in the top three only under the headroom weights and drops out under the demand and quality weights. I would invest in Biryani without conditions and treat South Indian and Mughlai as conditional picks: start with a small pilot of new listings in each, and commit more only if South Indian keeps its orders when demand matters most and Mughlai keeps its orders as new restaurants are added.

## (c) The gap after the third pick

The third cuisine (Mughlai, 0.2326) is only 0.2326 - 0.2063 = 0.0263 ahead of the fourth (Desserts, 0.2063), much smaller than the gap of 0.8050 - 0.3730 = 0.4320 between the first and second, so the third place is close to a toss-up and Desserts is almost as good a candidate.

## (d) A caveat and a limitation

Caveat: the score rests on correlation, not causation, so high orders per restaurant in Biryani do not prove that adding Biryani listings will raise total orders; new listings may simply split the orders that existing Biryani restaurants already get. Limitation: the data is a single monthly snapshot of listings, so it cannot show seasonality or whether a cuisine is growing or fading, and the rankings could look different in another month.
