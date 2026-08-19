import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "IKS_Water_Conservation_Dataset.xlsx"

df = pd.read_excel(DATA)

print("=" * 60)
print("IKS WATER CONSERVATION DATASET ANALYSIS")
print("=" * 60)
print("Shape:", df.shape)
print("\nColumns:")
for c in df.columns:
    print(" -", c)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nRecommended_System distribution:")
print(df["Recommended_System"].value_counts())

print("\nAncient_Water_System distribution:")
print(df["Ancient_Water_System"].value_counts())

print("\nUnique values:")
for c in df.columns:
    print(f"{c}: {df[c].nunique()}")
