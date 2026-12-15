import pandas as pd

df = pd.read_csv("data/pricing_project1.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Post_Period"] = (df["Date"] >= "2026-11-12").astype(int)
df["Price_Diff"] = df["Price"] - df["Competitor_Price"]

print("Week 2 Modeling Dataset Ready!")
print("Shape:", df.shape)
print(df.head())
