import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"

# rebuild the cleaned Tier-1 table with the Part B code (same folder as this file)
sys.path.insert(0, str(ROOT / "code"))
from part_b import build_tier1


def fmt(x):
    """Integers as integers, floats with 4 decimals."""
    if isinstance(x, (bool, np.bool_)):
        return "yes" if x else "no"
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    if isinstance(x, (float, np.floating)):
        return f"{float(x):.4f}"
    return str(x)


def zscore(series):
    """z = (value - mean of the column) / std of the column (pandas std as it is)."""
    return (series - series.mean()) / series.std()


def score_table(z, w_orders, w_rating, w_restaurants):
    s = (w_orders * z["z_mean_orders"]
         + w_rating * z["z_mean_rating"]
         + w_restaurants * z["z_restaurants"])
    return s.sort_values(ascending=False)


def main():
    OUT.mkdir(exist_ok=True)
    t1 = build_tier1()

    # ---------- the cuisine table, at full precision, in memory ----------
    cuisine = pd.DataFrame({
        "restaurants": t1.groupby("cuisine")["monthly_orders"].count(),
        "mean_orders": t1.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": t1.groupby("cuisine")["rating"].mean(),
    })

    # ---------- C.1 standardise and score ----------
    z = pd.DataFrame({
        "z_mean_orders": zscore(cuisine["mean_orders"]),
        "z_mean_rating": zscore(cuisine["mean_rating"]),
        "z_restaurants": zscore(cuisine["restaurants"]),
    })
    z["score"] = (0.50 * z["z_mean_orders"]
                  + 0.30 * z["z_mean_rating"]
                  - 0.20 * z["z_restaurants"])
    z = z.sort_values(by="score", ascending=False)
    z.to_csv(OUT / "part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    base_top3 = list(z.index[:3])

    # ---------- C.2 three alternative weight sets ----------
    weight_sets = {
        "demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40),
    }
    alt_top3 = {}
    for name, (w1, w2, w3) in weight_sets.items():
        alt_top3[name] = list(score_table(z, w1, w2, w3).index[:3])

    stable = [c for c in base_top3
              if all(c in alt_top3[name] for name in weight_sets)]

    # ---------- results file ----------
    R = {}
    for i in range(3):
        R[f"pick_{i + 1}"] = base_top3[i]
        R[f"pick_{i + 1}_score"] = z.loc[base_top3[i], "score"]
    for name in weight_sets:
        R["top3_" + name] = "; ".join(alt_top3[name])
    R["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    R["count_stable_in_all_four"] = len(stable)

    keys = ["pick_1", "pick_2", "pick_3",
            "pick_1_score", "pick_2_score", "pick_3_score",
            "top3_demand", "top3_quality", "top3_headroom",
            "stable_in_all_four", "count_stable_in_all_four"]
    text = "\n".join(f"{k} = {fmt(R[k])}" for k in keys)
    (OUT / "part_c_results.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
