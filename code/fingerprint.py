import sys
sys.path.insert(0, ".")
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "restaurants_raw.csv")

lines = [
    f"restaurants_raw.csv rows = {len(df)}",
    f"sum of monthly_orders = {int(df['monthly_orders'].sum())}",
    f"sum of price_for_two = {int(df['price_for_two'].sum())}",
]
(ROOT / "outputs").mkdir(exist_ok=True)
(ROOT / "outputs" / "fingerprint.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
