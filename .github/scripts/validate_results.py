"""Validate the exported result CSVs against the README catalog."""
from pathlib import Path
import sys
import pandas as pd

EXPECTED_ROWS = {
    "policy_comparison": 5,
    "lambda_tradeoff": 30,
    "roas_policy_monthly": 3,
    "ab_experiments": 4,
    "bid_shading": 15,
    "ope_estimates": 4,
    "ope_exploration": 5,
    "serving_smoke": 64,
}

failures = []
for name, expected in EXPECTED_ROWS.items():
    path = Path("results") / f"{name}.csv"
    if not path.exists():
        failures.append(f"missing file: {path}")
        continue
    df = pd.read_csv(path)
    if len(df) != expected:
        failures.append(f"{path}: {len(df)} rows, expected {expected}")
    if df.empty:
        failures.append(f"{path}: empty file")

if failures:
    print("CSV validation FAILED:")
    for f_ in failures:
        print(" -", f_)
    sys.exit(1)

print(f"CSV validation passed: {len(EXPECTED_ROWS)} tables, row counts match catalog.")
