import pandas as pd

week3_summary = pd.DataFrame([
    {
        "Diagnostic": "ATE & Subgroup CATE (High vs. Low Competitor Price)",
        "Method": "Cross-Fitted Double ML (LassoCV + LinearRegression)",
        "Result": "Positive causal revenue lift across both market tiers",
        "Status": "Verified"
    },
    {
        "Diagnostic": "Placebo-in-Space & Placebo-in-Time",
        "Method": "Synthetic Control SLSQP (Region_B & 2026-11-05)",
        "Result": "Near-zero placebo lift confirms no false positives",
        "Status": "Verified"
    },
    {
        "Diagnostic": "Leave-One-Donor-Out & Unobserved Confounder",
        "Method": "DoWhy Refuters & Donor Sensitivity Sweep",
        "Result": "Causal effect direction & magnitude remain robust",
        "Status": "Verified"
    },
    {
        "Diagnostic": "K-Fold Cross-Validation Reliability",
        "Method": "3-Fold & 5-Fold Out-of-Sample Residualization",
        "Result": "Consistent ATE & stable outcome R2 across folds",
        "Status": "Verified"
    }
])

print("=== Week 3 Diagnostics & Robustness Summary ===")
print(week3_summary.to_string(index=False))
