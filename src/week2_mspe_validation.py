import numpy as np
from scipy.optimize import minimize
from src.data_loader import load_pricing_data
from src.split_periods import get_pre_post
from src.mspe_metrics import calculate_mspe, calculate_rmse
from src.config import TREATED_REGION, DONOR_REGIONS

df = load_pricing_data()
pivot = df.pivot(index="Date", columns="Region", values="Revenue")
pre, _ = get_pre_post(df)
pre_pivot = pivot.loc[pre["Date"].unique()]

y_treated = pre_pivot[TREATED_REGION].values
X_donors = pre_pivot[DONOR_REGIONS].values

res = minimize(
    lambda w: calculate_mspe(y_treated, X_donors @ w),
    [1 / 3, 1 / 3, 1 / 3],
    method="SLSQP",
    bounds=[(0, 1)] * 3,
    constraints={"type": "eq", "fun": lambda w: np.sum(w) - 1},
)

synthetic_pre = X_donors @ res.x
print("Week 2 Pre-Treatment MSPE:", round(calculate_mspe(y_treated, synthetic_pre), 4))
print("Week 2 Pre-Treatment RMSE:", round(calculate_rmse(y_treated, synthetic_pre), 4))
