import pandas as pd

df = pd.read_csv("data/pricing_project1.csv")

expected_cols = [
    "Date",
    "Region",
    "Product",
    "Price",
    "Units_Sold",
    "Revenue",
    "Treatment",
    "Competitor_Price",
]
assert list(df.columns) == expected_cols, "Column mismatch!"
assert df.isna().sum().sum() == 0, "Missing values found!"

treated_regions = df[df["Treatment"] == 1]["Region"].unique().tolist()
donor_regions = [
    r for r in df["Region"].unique() if r not in treated_regions
]

print("Week 1 Verification Passed!")
print("Shape:", df.shape)
print("Treated Region:", treated_regions)
print("Donor Pool:", donor_regions)
