import numpy as np
from scipy.optimize import minimize
from src.data_loader import load_pricing_data
from src.split_periods import get_pre_post
from src.mspe_metrics import calculate_mspe
from src.config import TREATED_REGION, DONOR_REGIONS

df = load_pricing_data()
pivot = df.pivot(index="Date", columns="Region", values="Revenue")
pre, post = get_pre_post(df)

pre_pivot = pivot.loc[pre["Date"].unique()]
post_pivot = pivot.loc[post["Date"].unique()]

res = minimize(
    lambda w: calculate_mspe(pre_pivot[TREATED_REGION].values, pre_pivot[DONOR_REGIONS].values @ w),
    [1 / 3, 1 / 3, 1 / 3],
    method="SLSQP",
    bounds=[(0, 1)] * 3,
    constraints={"type": "eq", "fun": lambda w: np.sum(w) - 1},
)

synthetic_post = post_pivot[DONOR_REGIONS].values @ res.x
actual_post = post_pivot[TREATED_REGION].values
avg_lift = float(np.mean(actual_post - synthetic_post))

print("Post-Treatment Actual Revenue:", np.round(actual_post, 2))
print("Post-Treatment Synthetic Counterfactual:", np.round(synthetic_post, 2))
print("Average Causal Revenue Lift:", round(avg_lift, 2))
