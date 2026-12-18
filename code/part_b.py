import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "restaurants_raw.csv"
OUT = ROOT / "outputs"

# helpers.py may sit in the repo root or in code/; fall back to local copies if it is missing
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "code"))
try:
    from helpers import welch_test, fmt
except (ImportError, SyntaxError):
    from scipy import stats

    def fmt(x):
        if isinstance(x, (bool, np.bool_)):
            return "yes" if x else "no"
        if isinstance(x, (int, np.integer)):
            return str(int(x))
        if isinstance(x, (float, np.floating)):
            return f"{float(x):.4f}"
        return str(x)

    def welch_test(a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
        t = (a.mean() - b.mean()) / np.sqrt(va + vb)
        dof = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
        return a.mean(), b.mean(), t, dof, stats.t.cdf(t, dof)

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad",
         "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(x):
    s = x.strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(x):
    s = x.strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_chain(x):
    if not isinstance(x, str):
        return 0
    return 1 if x.strip().lower() in ("yes", "y") else 0


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def build_tier1():
    """Repeat the Part A cleaning steps and return the cleaned Tier-1 table."""
    df = pd.read_csv(RAW).drop_duplicates(keep="first").copy()

    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)

    # medians of the valid values, all computed before anything is replaced
    med_rating = df.loc[df["rating"] <= 5, "rating"].median()
    med_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    med_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # blank ratings: mean of the non-blank ratings, computed after the replacement above
    df["rating"] = df["rating"].fillna(df["rating"].mean())

    # whole numbers stay whole numbers
    df["monthly_orders"] = df["monthly_orders"].astype(int)
    df["price_for_two"] = df["price_for_two"].astype(int)

    t1 = df[df["city"].map(lambda c: c in TIER1)].copy()
    t1["price_tier"] = t1["price_for_two"].map(price_tier)
    return t1


def main():
    OUT.mkdir(exist_ok=True)
    t1 = build_tier1()
    R = {}

    # ---------- B.1 cuisine table ----------
    cuisine = pd.DataFrame({
        "restaurants": t1.groupby("cuisine")["monthly_orders"].count(),
        "total_orders": t1.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": t1.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": t1.groupby("cuisine")["rating"].mean(),
    })
    cuisine = cuisine.sort_values(by="total_orders", ascending=False)
    cuisine.to_csv(OUT / "part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")

    by_mean = cuisine.sort_values(by="mean_orders", ascending=False)
    R["top_cuisine_by_total_orders"] = cuisine.index[0]
    R["top_cuisine_total_orders"] = cuisine.loc[cuisine.index[0], "total_orders"]
    R["top_cuisine_by_mean_orders"] = by_mean.index[0]
    R["top_cuisine_mean_orders"] = by_mean.loc[by_mean.index[0], "mean_orders"]

    # ---------- B.1 price-tier table ----------
    tier = pd.DataFrame({
        "restaurants": t1.groupby("price_tier")["monthly_orders"].count(),
        "total_orders": t1.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": t1.groupby("price_tier")["monthly_orders"].mean(),
    })
    tier = tier.sort_values(by="mean_orders", ascending=False)
    tier.to_csv(OUT / "part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")

    R["top_price_tier_by_mean_orders"] = tier.index[0]
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        R["mean_orders_" + name] = tier.loc[name, "mean_orders"]

    # ---------- B.1 cuisine x price-tier cells ----------
    t1["cell"] = t1["cuisine"] + " | " + t1["price_tier"]
    cell = pd.DataFrame({
        "restaurants": t1.groupby("cell")["monthly_orders"].count(),
        "mean_orders": t1.groupby("cell")["monthly_orders"].mean(),
    })
    cell = cell[cell["restaurants"] >= 10]
    cell = cell.sort_values(by="mean_orders", ascending=False)
    cell[["restaurants", "mean_orders"]].to_csv(
        OUT / "part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    R["cells_with_10_or_more"] = len(cell)
    R["best_cell"] = cell.index[0]
    R["best_cell_mean_orders"] = cell.loc[cell.index[0], "mean_orders"]

    # ---------- B.2 two tests (alpha = 0.05, one-tailed, H1: mean(a) < mean(b)) ----------
    premium = t1[t1["price_tier"] == "Premium"]["monthly_orders"]
    mid = t1[t1["price_tier"] == "Mid"]["monthly_orders"]
    pizza = t1[t1["cuisine"] == "Pizza"]["monthly_orders"]
    mughlai = t1[t1["cuisine"] == "Mughlai"]["monthly_orders"]

    for n, (a, b) in enumerate([(premium, mid), (pizza, mughlai)], start=1):
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        R[f"test{n}_mean_a"] = mean_a
        R[f"test{n}_mean_b"] = mean_b
        R[f"test{n}_t"] = t
        R[f"test{n}_df"] = dof
        R[f"test{n}_p_one_tail"] = p
        R[f"test{n}_reject_h0"] = "yes" if p < 0.05 else "no"

    keys = [
        "top_cuisine_by_total_orders", "top_cuisine_total_orders",
        "top_cuisine_by_mean_orders", "top_cuisine_mean_orders",
        "top_price_tier_by_mean_orders",
        "mean_orders_Budget", "mean_orders_Mid", "mean_orders_Premium", "mean_orders_Luxe",
        "cells_with_10_or_more", "best_cell", "best_cell_mean_orders",
        "test1_mean_a", "test1_mean_b", "test1_t", "test1_df", "test1_p_one_tail", "test1_reject_h0",
        "test2_mean_a", "test2_mean_b", "test2_t", "test2_df", "test2_p_one_tail", "test2_reject_h0",
    ]
    text = "\n".join(f"{k} = {fmt(R[k])}" for k in keys)
    (OUT / "part_b_results.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
