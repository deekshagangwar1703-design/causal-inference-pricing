import numpy as np
from src.data_loader import load_pricing_data
from src.split_periods import get_pre_post
from src.mspe_metrics import calculate_mspe, calculate_rmse
from src.dml_estimator import compute_dml_theta
from src.config import TREATED_REGION, DONOR_REGIONS

df = load_pricing_data()
pre, post = get_pre_post(df)

assert len(pre) > 0 and len(post) > 0, "Pre/Post split failed!"
assert TREATED_REGION == "Region_A"
assert len(DONOR_REGIONS) == 3

# Quick sanity check on helper metrics
assert round(calculate_mspe(np.array([10, 12]), np.array([10, 10])), 2) == 2.0
assert round(calculate_rmse(np.array([10, 12]), np.array([10, 10])), 4) == 1.4142
assert round(compute_dml_theta(np.array([1.0, -1.0]), np.array([5.0, -5.0])), 2) == 5.0

print("All Week 2 Pipeline Modules & Metrics Verified Successfully!")
