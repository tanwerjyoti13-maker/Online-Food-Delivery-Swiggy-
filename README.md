# Online Food Delivery (Swiggy) - Part A: Decision Frame and Data Foundation

## Fingerprint

`generate_data.py` was run once and the output file `data/restaurants_raw.csv` was fingerprinted. These exact lines are in `outputs/fingerprint.txt`:

```
restaurants_raw.csv rows = 1665 
sum of monthly_orders = 538485. 
sum of price_for_two = 800700.  
```

## How to reproduce

1. `python generate_data.py` writes `data/restaurants_raw.csv`.
2. `python code/part_a.py` reads the raw file, applies the cleaning rules below in order and writes `outputs/part_a_results.txt`.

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

- `code/part_a.py` - cleaning script
- `outputs/part_a_results.txt` - the 25 required keys
- `outputs/fingerprint.txt` - fingerprint lines
- `docs/kpi_tree.md` - KPI tree for the North Star
- `docs/data_dictionary.md` - data dictionary for the raw file
