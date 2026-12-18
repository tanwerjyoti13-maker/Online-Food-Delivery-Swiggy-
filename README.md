# Online Food Delivery (Swiggy) - Decision Analysis

Part A builds the cleaned data foundation, Part B finds where the orders are and tests two claims, Part C scores cuisines for investment, and Part D wraps the results in an AI assistant, a chart specification and an executive memo.

## Fingerprint

`generate_data.py` was run once and the output file `data/restaurants_raw.csv` was fingerprinted. These exact lines are in `outputs/fingerprint.txt`:

```
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## How to reproduce

1. `python generate_data.py` writes `data/restaurants_raw.csv`.
2. `python code/part_a.py` reads the raw file, applies the cleaning rules below in order and writes `outputs/part_a_results.txt`.
3. `python code/part_b.py` rebuilds the cleaned Tier-1 table and writes `outputs/part_b_results.txt` and the three Part B tables.
4. `python code/part_c.py` builds the cuisine scores from the Part B code and writes `outputs/part_c_scores.csv` and `outputs/part_c_results.txt`. It imports `code/part_b.py`, so keep both files in the `code/` folder.

## Cleaning rules and why each is reasonable

1. **Duplicates:** an exact copy of an earlier row describes the same restaurant twice, so it would double-count orders and listings; the first occurrence is kept and the original row order is preserved (45 rows removed).
2. **Defect counts:** all defects are counted after de-duplication and before any replacement, so the counts describe the data as it really arrives and are not changed by my own fixes.
3. **Text standardisation:** the same city or cuisine written with different case, spaces or old names (Bangalore, Bombay, Madras) would split one group into several, so spellings are mapped to one standard form (24 city spellings become 12, 21 cuisine spellings become 12); `is_chain` is turned into 1/0 because the raw column mixes Yes, yes, Y, No, no and N.
4. **Impossible values:** a rating above 5, a price above 3000 or negative orders cannot be true, so each is replaced by the median of the valid values of that column, which is robust to the outliers themselves; the three medians (4.1000, 370.0000, 278.0000) were all computed on the de-duplicated table before anything was replaced.
5. **Blank ratings:** a blank rating is a missing value on a restaurant whose other fields are valid, so the row is kept and filled with the mean of the observed ratings (4.0911), which was computed after step 4 and before filling so it does not include the fill values.
6. **Scope:** the decision is about the eight Tier-1 cities, so the 363 Tier-2 rows are excluded and every result after this step uses only the 1257 Tier-1 rows.
7. **Price tier:** a restaurant is assigned Budget (below 300), Mid (300-599), Premium (600-999) or Luxe (1000 or more) from the cleaned `price_for_two`, so price bands use the same repaired prices as everything else.

## Order of computation

Medians (rule 4) and the observed mean (rule 5) are always calculated before they are used to replace anything. A duplicate is dropped but a blank rating is kept and filled because a duplicate adds a false extra restaurant, while a blank rating is still a real restaurant whose other fields (orders, price) are valid.

## Files

**Data and generator**
- `generate_data.py` - generates the raw data
- `data/restaurants_raw.csv` - raw restaurant data

**Code**
- `code/part_a.py` - cleaning script (Part A)
- `code/part_b.py` - cuisine, price-tier and cell tables and two hypothesis tests (Part B)
- `code/part_c.py` - cuisine investment score and weight-stability check (Part C)

**Outputs**
- `outputs/fingerprint.txt` - fingerprint lines
- `outputs/part_a_results.txt` - the 25 required keys
- `outputs/part_b_results.txt` - Part B results and test statistics
- `outputs/part_b_cuisine_table.csv` - orders and ratings by cuisine
- `outputs/part_b_tier_table.csv` - orders by price tier
- `outputs/part_b_cell_table.csv` - orders by cuisine and price tier (cells with at least 10 restaurants)
- `outputs/part_c_scores.csv` - investment score for the 12 cuisines
- `outputs/part_c_results.txt` - picks, scores and stability results

**Documents**
- `docs/kpi_tree.md` - KPI tree for the North Star
- `docs/data_dictionary.md` - data dictionary for the raw file
- `docs/part_b_findings.md` - Part B findings in words
- `docs/part_c_findings.md` - Part C recommendation for the category lead
- `docs/chart_spec.md` - specification of three charts and the dashboard
- `docs/executive_memo.md` - executive memo for the category lead

**AI assistant (Part D)**
- `agent/agent_spec.md` - specification of the Cuisine Investment Advisor
- `agent/grounding_pack.md` - grounding facts, decision guidelines and guardrails
- `agent/baseline_run.md` - run with no specification or grounding pack
- `agent/run_1.md` - run with the specification and grounding pack
- `agent/verification_log.md` - claims checked against my outputs, defects and comparison
