import pandas as pd

df = pd.read_csv("data/pricing_project1.csv")
df["Date"] = pd.to_datetime(df["Date"])

pre = df[df["Date"] < "2026-11-12"]
post = df[df["Date"] >= "2026-11-12"]

summary = df.groupby(["Region", "Treatment"]).agg(
    days=("Date", "nunique"),
    avg_price=("Price", "mean"),
    avg_comp_price=("Competitor_Price", "mean"),
    total_revenue=("Revenue", "sum")
)

print("Pre-treatment window:", pre["Date"].min().date(), "to", pre["Date"].max().date())
print("Post-treatment window:", post["Date"].min().date(), "to", post["Date"].max().date())
print("\nRegional Summary:\n", summary)

https://github.com/deekshagangwar1703-design/causal-inference-pricing
