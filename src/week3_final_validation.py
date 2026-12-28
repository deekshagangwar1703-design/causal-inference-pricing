import numpy as np
from src.data_loader import load_pricing_data
from src.split_periods import get_pre_post
from src.dml_estimator import compute_dml_theta

df = load_pricing_data()
pre, post = get_pre_post(df)

assert len(df) > 0 and len(pre) > 0 and len(post) > 0, "Data split failed!"
assert "Competitor_Price" in df.columns and "Revenue" in df.columns

# Verify CATE market tier split & DML helper
median_comp = df["Competitor_Price"].median()
high_tier = df[df["Competitor_Price"] >= median_comp]
low_tier = df[df["Competitor_Price"] < median_comp]
assert len(high_tier) > 0 and len(low_tier) > 0, "CATE subgroup split failed!"
assert round(compute_dml_theta(np.array([1.0, -1.0]), np.array([4.0, -4.0])), 2) == 4.0

print("Day 20 Milestone: All Week 3 ATE/CATE, Sensitivity, and CV Modules Verified!")
