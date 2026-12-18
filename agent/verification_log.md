# Verification Log

I checked claims from the guided reply (`agent/run_1.md`) against my committed outputs, and I checked the baseline reply (`agent/baseline_run.md`) the same way. Final accountability for the recommendation is mine.

## Claims checked

| # | Claim from the guided reply | Checked against (file and value) | Verdict |
|---|---|---|---|
| 1 | Biryani has mean_orders 590.3534, mean_rating 4.1004, 116 restaurants and score 0.8050 | outputs/part_b_cuisine_table.csv: 590.3534, 4.1004, 116; outputs/part_c_scores.csv: 0.8050 | supported |
| 2 | South Indian has mean_orders 442.5410, mean_rating 4.1838, 122 restaurants and score 0.3730 | outputs/part_b_cuisine_table.csv: 442.5410, 4.1838, 122; outputs/part_c_scores.csv: 0.3730 | supported |
| 3 | Mughlai has mean_orders 332.2267, mean_rating 4.2032, 75 restaurants and score 0.2326 | outputs/part_b_cuisine_table.csv: 332.2267, 4.2032, 75; outputs/part_c_scores.csv: 0.2326 | supported |
| 4 | Biryani is the only stable pick: in the top three of the base ranking and of all three alternative sets | outputs/part_c_results.txt: stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 5 | South Indian is in the top three of the base and demand rankings only | outputs/part_c_results.txt: top3_demand = Biryani; North Indian; South Indian, and South Indian is absent from top3_quality and top3_headroom | supported |
| 6 | Mughlai is in the top three of the base and headroom rankings only | outputs/part_c_results.txt: top3_headroom = Biryani; Mughlai; Bakery, and Mughlai is absent from top3_demand and top3_quality | supported |
| 7 | Desserts is fourth in the base ranking at 0.2063, close to Mughlai's 0.2326 | outputs/part_c_scores.csv: Desserts 0.2063 in row 4, Mughlai 0.2326 in row 3, difference 0.2326 - 0.2063 = 0.0263 | supported |
| 8 | The data is one monthly snapshot of listings in eight Tier-1 cities | outputs/part_a_results.txt has tier1_rows = 1257 and no statement about a monthly snapshot | unsupported (by the file the grounding pack names; the snapshot wording comes from the project brief) |
| 9 | "Start with a full Biryani push" (message 1) and "Commit to Biryani" (message 2) | outputs/part_b_cuisine_table.csv and outputs/part_c_scores.csv show Biryani's orders and score, but no file shows that adding listings raises orders | unsupported |

## Defects found

1. **Behaviour defect (guided reply to message 1).** The assistant answered before any question had been asked and opened with "here is the recommendation the agent would produce". It acted out the agent instead of waiting for the question, and it started with a preamble although the specification asks for a one-line answer first. The grounding pack supplied the content, but the spec did not say what to do with a message that contains no question.
2. **Recommendation the numbers do not fully support (both guided replies).** "Full Biryani push" and "Commit to Biryani" go further than my outputs. The data shows only an association, and my `docs/part_c_findings.md` warns that new Biryani listings may split the orders that existing Biryani restaurants already get. The numbers support naming Biryani as the firm pick, not an unlimited push. My grounding guidelines said only conditional picks should be piloted, and I should have said that even a firm pick should start in stages.
3. **Important fact left out (both guided replies).** Both replies discuss Desserts as the near miss but never say that Desserts ranks first under the quality weights (`outputs/part_c_results.txt`: top3_quality = Desserts; Bakery; Biryani). Reply 2 even suggests Desserts "as a comparison". A reader would underestimate how much the picks depend on the weights.
4. **Defect in my own grounding pack.** Fact 17 gives `outputs/part_a_results.txt` as the source for "one monthly snapshot", but that file does not say it (claim 8). I am leaving the committed pack unchanged so it matches exactly what I pasted in `agent/run_1.md`, and I record the wrong source here.
5. **Recommendation outside my data (baseline reply).** The baseline recommended Regional Indian, Mexican and Korean, and suggested checking Tibetan. None of these is one of the 12 cuisines in `outputs/part_b_cuisine_table.csv`, so its answer cannot be tested against my data. My outputs give Biryani, South Indian and Mughlai (`outputs/part_c_results.txt`).
6. **Figures and confidence not backed by my files (baseline reply).** The baseline quoted 9x growth for Pahari orders, 16 million Mexican orders, 4.7 million Korean orders and over 12 million Tibetan orders. None appears in my outputs (the whole Tier-1 catalogue in `outputs/part_a_results.txt` has total_monthly_orders = 480255), so I cannot support them from my files. Its confidence labels (fairly high, medium, low to medium) are also not tied to any test, whereas my outputs give a stability result (count_stable_in_all_four = 1).

## Baseline versus guided

The grounding pack replaced a generic answer built from outside public reports (Regional Indian, Mexican and Korean, none of which is in my 12-cuisine data) with an answer built from my own numbers (Biryani, South Indian and Mughlai with scores 0.8050, 0.3730 and 0.2326), plus stability results and the one-snapshot caveat. It did not stop the guided assistant from answering before a question was asked, recommending a stronger next step than the data supports, leaving out that Desserts ranks first under the quality weights, or passing on the wrong source I gave for fact 17. The pack therefore makes the reply checkable against my files, but I can trust it only after I have checked each claim against them, as this log does.
