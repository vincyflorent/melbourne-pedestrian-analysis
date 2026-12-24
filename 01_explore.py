"""Step 1: look at the raw Melbourne pedestrian data before changing anything.

Usage:  python 01_explore.py path/to/pedestrian_counts.csv
Run it, read the output, and write down what you notice in your README.
"""
import sys
import pandas as pd

path = sys.argv[1]
df = pd.read_csv(path, low_memory=False)

print("ROWS, COLUMNS:", df.shape)
print("\nCOLUMNS AND TYPES")
print(df.dtypes)
print("\nFIRST 5 ROWS")
print(df.head())
print("\nMISSING VALUES PER COLUMN")
print(df.isna().sum())
print("\nDUPLICATE ROWS:", df.duplicated().sum())
print("\nSUMMARY OF NUMBER COLUMNS")
print(df.describe())

# Try to spot the date/time column and show the range.
for col in df.columns:
    if any(k in col.lower() for k in ("date", "time")):
        parsed = pd.to_datetime(df[col], errors="coerce", utc=True)
        print(f"\n{col}: {parsed.min()} to {parsed.max()} (unparseable: {parsed.isna().sum()})")
