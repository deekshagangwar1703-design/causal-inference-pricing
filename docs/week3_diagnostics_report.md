# Week 3 Diagnostics & Sensitivity Report
**Project:** Causal Inference & Synthetic Control Engine for Algorithmic Pricing  
**Group:** Group No - 06 (Deeksha, Falak, Kanak, Yamini)  

## 1. Key Week 3 Deliverables Completed
- **ATE & Subgroup CATE Quantification (`src/week3_cate_analysis.py`):** Measured heterogeneous treatment effects across High vs. Low `Competitor_Price` tiers using cross-fitted Double Machine Learning.
- **Placebo & Donor Sensitivity Tests (`src/week3_placebo_space.py`):** Verified near-zero placebo lift on untreated `Region_B` and pre-intervention date `2026-11-05`, alongside leave-one-donor-out stability checks.
- **Cross-Validation Reliability (`src/week3_cv_reliability.py`):** Validated 3-fold and 5-fold out-of-sample RMSE, $R^2$, and consistent DML ATE estimates across folds.
