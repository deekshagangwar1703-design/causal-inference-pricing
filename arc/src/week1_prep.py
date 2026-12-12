import pandas as pd

df = pd.read_csv("data/pricing_project1.csv")
df["Date"] = pd.to_datetime(df["Date"])

intervention_date = pd.to_datetime("2026-11-12")
pre_treatment = df[df["Date"] < intervention_date]
post_treatment = df[df["Date"] >= intervention_date]

print("Total rows:", len(df))
print("Pre-treatment rows (baseline):", len(pre_treatment))
print("Post-treatment rows (test window):", len(post_treatment))
print("\nAverage Revenue by Region & Period:")
print(df.groupby(["Region", "Treatment"])["Revenue"].mean())
