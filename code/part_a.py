from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "restaurants_raw.csv"
OUT = ROOT / "outputs" / "part_a_results.txt"

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad",
         "Chennai", "Kolkata", "Pune", "Ahmedabad"]


# ---------- helper functions ----------
def load_csv(path):
    """Read a CSV file into a DataFrame (row order exactly as in the file)."""
    return pd.read_csv(path)


def drop_exact_duplicates(df):
    """Drop exact duplicate rows, keeping the FIRST occurrence and the original order."""
    return df.drop_duplicates(keep="first")


def count_distinct(series):
    """Number of distinct non-blank values in a column."""
    return int(series.dropna().nunique())


def fmt(x):
    """Integers as integers, floats with 4 decimals."""
    if isinstance(x, (bool, np.bool_)):
        return "yes" if x else "no"
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    if isinstance(x, (float, np.floating)):
        return f"{float(x):.4f}"
    return str(x)


# ---------- text standardisers (used with .map) ----------
CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(x):
    if not isinstance(x, str):
        return x
    s = x.strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(x):
    if not isinstance(x, str):
        return x
    s = x.strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_chain(x):
    if not isinstance(x, str):
        return 0
    s = x.strip().lower()
    return 1 if s in ("yes", "y") else 0


def is_tier1(city):
    return city in TIER1


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def main():
    results = {}

    # ---- Step 1: duplicates (count, then drop, keep first, keep order) ----
    raw = load_csv(RAW)
    results["raw_rows"] = len(raw)
    df = drop_exact_duplicates(raw).copy()
    results["duplicate_rows"] = results["raw_rows"] - len(df)
    results["rows_after_dedupe"] = len(df)

    # ---- Step 2: count the defects (after dedupe, before any replacement) ----
    results["blank_rating"] = int(df["rating"].isna().sum())
    results["impossible_rating"] = int((df["rating"] > 5).sum())
    results["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    results["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    results["distinct_city_spellings_before"] = count_distinct(df["city"])
    results["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # For the data dictionary: is_chain values other than exactly Yes / No
    bad_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())
    print("is_chain rows other than exactly Yes/No:", bad_chain)

    # ---- Step 3: standardise text ----
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    results["distinct_city_after"] = count_distinct(df["city"])
    results["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # ---- Step 4: impossible values -> median of VALID values ----
    # all three medians are computed first, on the de-duplicated table, before replacing
    med_rating = df.loc[df["rating"] <= 5, "rating"].median()
    med_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    med_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    results["median_valid_rating"] = med_rating
    results["median_valid_price"] = med_price
    results["median_valid_orders"] = med_orders

    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # ---- Step 5: blank ratings -> mean of non-blank ratings (after step 4) ----
    mean_observed = df["rating"].mean()
    results["mean_rating_observed"] = mean_observed
    df["rating"] = df["rating"].fillna(mean_observed)

    # ---- Step 6: scope = Tier-1 cities only ----
    in_scope = df["city"].map(is_tier1)
    t1 = df[in_scope].copy()
    results["tier1_rows"] = len(t1)
    results["tier2_rows_excluded"] = len(df) - len(t1)
    results["chain_restaurants"] = int(t1["is_chain"].sum())

    # ---- Step 7: price tier ----
    t1["price_tier"] = t1["price_for_two"].map(price_tier)
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        results["tier_" + name] = int((t1["price_tier"] == name).sum())

    results["total_monthly_orders"] = t1["monthly_orders"].sum()
    results["mean_monthly_orders"] = t1["monthly_orders"].mean()
    results["mean_rating_clean"] = t1["rating"].mean()

    # ---- Write results in the required order ----
    keys = [
        "raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_rating",
        "impossible_rating", "impossible_price", "negative_orders",
        "distinct_city_spellings_before", "distinct_cuisine_spellings_before",
        "distinct_city_after", "distinct_cuisine_after",
        "median_valid_rating", "median_valid_price", "median_valid_orders",
        "mean_rating_observed", "tier1_rows", "tier2_rows_excluded",
        "chain_restaurants", "tier_Budget", "tier_Mid", "tier_Premium",
        "tier_Luxe", "total_monthly_orders", "mean_monthly_orders",
        "mean_rating_clean",
    ]
    OUT.parent.mkdir(exist_ok=True)
    text = "\n".join(f"{k} = {fmt(results[k])}" for k in keys)
    OUT.write_text(text + "\n")
    print(text)

    if results["distinct_city_after"] != 12 or results["distinct_cuisine_after"] != 12:
        print("WARNING: expected exactly 12 distinct cities and 12 distinct cuisines")


if __name__ == "__main__":
    main()
