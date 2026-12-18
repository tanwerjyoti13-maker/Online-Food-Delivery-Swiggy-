# Part B Findings

All numbers come from `outputs/part_b_results.txt` and the three tables in `outputs/`. Significance level for both tests: alpha = 0.05.

## (a) Cuisines: total orders versus orders per restaurant

North Indian is first by total orders, with 97609 orders from 192 restaurants. Biryani is first by mean orders per restaurant, with 590.3534 orders per restaurant. The two differ because total orders equal the number of restaurants times the mean: North Indian has many more restaurants (192 against 116 for Biryani), so 192 x 508.3802 = 97609 gives it the larger total, even though its mean (508.3802) is lower than Biryani's (590.3534, and 116 x 590.3534 = 68481).

## (b) Price tiers and the best cuisine-and-price cell

The Mid tier leads with 433.1409 orders per restaurant, ahead of Budget (361.4941), Premium (325.3695) and Luxe (172.4222). Of the 26 cells with at least 10 restaurants, the best is Biryani | Mid, with 627.2469 orders per restaurant across 81 restaurants.

## (c) Test 1: Premium against Mid

- H0: the mean monthly orders of Premium restaurants is greater than or equal to that of Mid-tier restaurants.
- H1: the mean monthly orders of Premium restaurants is lower than that of Mid-tier restaurants.
- Alpha: 0.05, one-tailed.
- Result: Premium mean 325.3695, Mid mean 433.1409 (a difference of 433.1409 - 325.3695 = 107.7714), t = -6.6342, df = 414.6393, p = 0.0000 as printed (below 0.00005).
- Decision: p is below 0.05, so we reject H0. Premium restaurants receive fewer orders on average than Mid-tier restaurants.
- A Type I error would mean concluding that Premium restaurants get fewer orders than Mid-tier ones when in truth they get at least as many, so the business would wrongly pull promotion and onboarding effort away from Premium restaurants and lose orders it could have kept.

## (d) Test 2: Pizza against Mughlai

- H0: the mean monthly orders of Pizza restaurants is greater than or equal to that of Mughlai restaurants.
- H1: the mean monthly orders of Pizza restaurants is lower than that of Mughlai restaurants.
- Alpha: 0.05, one-tailed.
- Result: Pizza mean 332.1134, Mughlai mean 332.2267 (a difference of 332.2267 - 332.1134 = 0.1133), t = -0.0053, df = 159.8311, p = 0.4979.
- Decision: p is above 0.05, so we fail to reject H0.
- Failing to reject H0 is not proof that Pizza does at least as well as Mughlai: it only says this sample does not show Pizza to be lower, and a real gap could exist that 97 Pizza and 75 Mughlai restaurants are too few to detect. It is also not proof that the two cuisines are equal, because the test was built only to look for Pizza being lower and can never show that two means are exactly the same.
- A Type II error would mean that Pizza restaurants truly receive fewer orders than Mughlai ones but we fail to see it, so the business would treat the two cuisines as equally popular and miss that Pizza restaurants need extra support.

## (e) Correlation, not causation

Restaurant city could be a lurking variable: if Mid-tier restaurants are concentrated in cities with larger customer bases, those cities could produce the higher orders in the Mid tier without price itself causing them, because the data shows correlation, not causation.
