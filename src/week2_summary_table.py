import pandas as pd

summary = pd.DataFrame([
    {
        "Method": "Synthetic Control (SLSQP)",
        "Control_Mechanism": "Weighted Donor Pool (Region_B, Region_C, Region_D)",
        "Validation_Metric": "Pre-Treatment MSPE & RMSE",
        "Status": "Completed & Verified"
    },
    {
        "Method": "Double Machine Learning (Cross-Fitted)",
        "Control_Mechanism": "Confounder Residualization (Competitor_Price)",
        "Validation_Metric": "4-Fold Out-of-Sample R2 & 95% CI",
        "Status": "Completed & Verified"
    },
    {
        "Method": "DoWhy Causal DAG",
        "Control_Mechanism": "Backdoor Criterion + 3 Refutation Tests",
        "Validation_Metric": "Placebo, Random Common Cause, Data Subset",
        "Status": "Completed & Verified"
    }
])

print("=== Mid-Project Model Comparison Summary ===")
print(summary.to_string(index=False))
