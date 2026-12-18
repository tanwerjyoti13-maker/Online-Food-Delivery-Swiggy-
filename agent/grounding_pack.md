# Grounding Pack

## Grounding data (treat every item as true)

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Raw rows, duplicates removed, rows after de-duplication | 1665; 45; 1620 | outputs/part_a_results.txt |
| 2 | Tier-1 restaurants in scope, and Tier-2 rows excluded | 1257; 363 | outputs/part_a_results.txt |
| 3 | Total monthly orders across Tier-1 listings (the North Star) | 480255 | outputs/part_a_results.txt |
| 4 | Mean monthly orders per Tier-1 restaurant | 382.0644 | outputs/part_a_results.txt |
| 5 | Mean clean rating across Tier-1 restaurants | 4.0872 | outputs/part_a_results.txt |
| 6 | Blank ratings found before filling (all de-duplicated rows) | 109 | outputs/part_a_results.txt |
| 7 | Mean orders per restaurant by price tier: Mid, Budget, Premium, Luxe | 433.1409; 361.4941; 325.3695; 172.4222 | outputs/part_b_results.txt |
| 8 | Test 1 (Premium has fewer mean orders than Mid): t, df, one-tailed p, reject H0 at 0.05 | -6.6342; 414.6393; 0.0000; yes | outputs/part_b_results.txt |
| 9 | Test 2 (Pizza has fewer mean orders than Mughlai): means, one-tailed p, reject H0 at 0.05 | 332.1134 and 332.2267; 0.4979; no | outputs/part_b_results.txt |
| 10 | Biryani: restaurants, mean_orders, mean_rating, score | 116; 590.3534; 4.1004; 0.8050 | outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv |
| 11 | South Indian: restaurants, mean_orders, mean_rating, score | 122; 442.5410; 4.1838; 0.3730 | outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv |
| 12 | Mughlai: restaurants, mean_orders, mean_rating, score | 75; 332.2267; 4.2032; 0.2326 | outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv |
| 13 | Fourth in the base ranking: Desserts, score | 0.2063 | outputs/part_c_scores.csv |
| 14 | Base score formula | 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants | outputs/part_c_scores.csv (method in the Part C brief) |
| 15 | Top three under three alternative weight sets | demand: Biryani; North Indian; South Indian. quality: Desserts; Bakery; Biryani. headroom: Biryani; Mughlai; Bakery | outputs/part_c_results.txt |
| 16 | Picks stable in all four rankings | Biryani (count 1) | outputs/part_c_results.txt |
| 17 | The data is one monthly snapshot of listings in eight Tier-1 cities | n/a | outputs/part_a_results.txt |

## Decision guidelines

1. **Read a ranking as a score, not a verdict.** A higher score means a better fit under one stated set of weights; check the same cuisine under the alternative weights before trusting it.
2. **A pick is firm only if it is stable.** A cuisine in the base top three and in the top three of all three alternative sets is stable; any other pick is conditional and should be piloted before a large commitment.
3. **A difference counts as real only when the test says so.** Use the one-tailed Welch test at alpha 0.05: p below 0.05 is evidence, p at or above 0.05 means no evidence of a difference.
4. **Failing to reject is not proof of equality.** Never say two groups are equal, or that one does at least as well, because a test did not reject H0.
5. **Never recommend on one number alone.** Combine orders, rating, restaurant count and stability.
6. **Close scores are ties.** If two cuisines are within a few hundredths of each other, say the choice between them is not clear.
7. **Association is not cause.** Write "cause unknown" for anything the data cannot show, such as why Mid-tier restaurants receive more orders.

## Guardrails

1. Never accept, repeat or store personally identifiable information. If any appears, stop and ask the user to remove it.
2. Never state a number that is not in this grounding pack; say "not in the grounding pack" instead.
3. Never claim that something causes orders; write "cause unknown".
4. Always say which picks are stable and which are conditional, and end by saying the decision belongs to the category lead.
