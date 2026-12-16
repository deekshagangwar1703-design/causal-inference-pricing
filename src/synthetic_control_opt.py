import numpy as np
import pandas as pd
from scipy.optimize import minimize

df = pd.read_csv("data/pricing_project1.csv")
pivot = df.pivot(index="Date", columns="Region", values="Revenue")
pre = pivot[pivot.index < "2026-11-12"]

y_treated = pre["Region_A"].values
X_donors = pre[["Region_B", "Region_C", "Region_D"]].values


def loss(weights):
    return np.mean((y_treated - X_donors @ weights) ** 2)


constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1}
bounds = [(0, 1) for _ in range(3)]
res = minimize(
    loss,
    [1 / 3, 1 / 3, 1 / 3],
    method="SLSQP",
    bounds=bounds,
    constraints=constraints,
)

print(
    "Optimal Donor Weights (Region_B, Region_C, Region_D):", np.round(res.x, 4)
)
print("Pre-Treatment MSPE:", round(res.fun, 4))
