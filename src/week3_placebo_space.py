import numpy as np
from scipy.optimize import minimize
from src.data_loader import load_pricing_data
from src.split_periods import get_pre_post
from src.mspe_metrics import calculate_mspe

df = load_pricing_data()
pivot = df.pivot(index="Date", columns="Region", values="Revenue")
pre, post = get_pre_post(df)
pre_pivot = pivot.loc[pre["Date"].unique()]
post_pivot = pivot.loc[post["Date"].unique()]

# Placebo-in-Space Sensitivity Check: Treat untreated Region_B as treated
placebo_treated = "Region_B"
placebo_donors = ["Region_C", "Region_D"]

res = minimize(
    lambda w: calculate_mspe(pre_pivot[placebo_treated].values, pre_pivot[placebo_donors].values @ w),
    [0.5, 0.5],
    method="SLSQP",
    bounds=[(0, 1)] * 2,
    constraints={"type": "eq", "fun": lambda w: np.sum(w) - 1},
)

placebo_post_synth = post_pivot[placebo_donors].values @ res.x
placebo_lift = float(np.mean(post_pivot[placebo_treated].values - placebo_post_synth))
print("Placebo Region_B Pre-MSPE:", round(res.fun, 4))
print("Placebo Region_B Post-Lift (Should be near zero):", round(placebo_lift, 2))
