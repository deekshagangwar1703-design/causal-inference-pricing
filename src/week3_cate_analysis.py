import numpy as np
import pandas as pd
from sklearn.linear_model import LassoCV, LinearRegression
from sklearn.model_selection import KFold
from src.data_loader import load_pricing_data

df = load_pricing_data()
median_comp = df["Competitor_Price"].median()
df["Market_Tier"] = np.where(df["Competitor_Price"] >= median_comp, "High_Competitor_Price", "Low_Competitor_Price")

for tier, sub in df.groupby("Market_Tier"):
    Y, T, X = sub["Revenue"].values, sub["Treatment"].values, sub[["Competitor_Price"]].values
    kf = KFold(n_splits=3, shuffle=True, random_state=42)
    y_res, t_res = np.zeros_like(Y, dtype=float), np.zeros_like(T, dtype=float)

    for tr, te in kf.split(X):
        y_res[te] = Y[te] - LassoCV(cv=3).fit(X[tr], Y[tr]).predict(X[te])
        t_res[te] = T[te] - LinearRegression().fit(X[tr], T[tr]).predict(X[te])

    cate = float(np.sum(t_res * y_res) / np.sum(t_res ** 2))
    print(f"Subgroup CATE ({tier}): {cate:.2f}")
