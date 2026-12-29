# Causal Inference & Synthetic Control Engine for Algorithmic Pricing

## Project Overview

Our project aims to estimate the actual revenue impact of dynamic pricing changes using causal inference and synthetic control methods.

## Project Objectives

* Understand the impact of pricing changes on revenue.
* Study causal inference techniques.
* Analyse transaction and competitor pricing data.
* Estimate Average Treatment Effect (ATE).
* Develop an interactive pricing analysis application.

## Team Structure

* ** Group leader: ** Deeksha
* ** Team Member 2:** Falak
* ** Team Member 3:** Kanak
* ** Team Member 4:** Yamini 

## Technologies

* Python
* Pandas
* DoWhy
* EconML
* Streamlit

## Project Status

## Status: Week 1 completed 
**current Status:** Week 2 tasks completed & Mid-Project Review ready.
## Project Progress Status
- **Week 1 (Dec 8 – Dec 15):** Completed — Data ingestion, DoWhy causal DAG & confounder identification, pre/post treatment split, and branch setup.
- **Week 2 (Dec 16 – Dec 22):** Completed — Synthetic Control donor optimization, pre-treatment MSPE validation, and Double Machine Learning (DML).
-  - **Week 3 (Dec 23 – Dec 29):** Completed — ATE & subgroup CATE quantification across competitor price tiers, placebo-in-space/time & leave-one-donor-out sensitivity checks, and k-fold cross-validation reliability diagnostics.
-
## Mid-Project Review Key Outputs (End of Week 2)

| Component | Module / Notebook | Key Output |
| :--- | :--- | :--- |
| **Causal DAG & Refutation** | `falak:notebooks/01_causal_dag_dowhy.ipynb` | `Competitor_Price` controlled as confounder; passed Random Common Cause, Placebo, and 80% Subset tests |
| **Synthetic Control Baseline** | `kanak:notebooks/02_synthetic_control.ipynb`, `src/synthetic_control_opt.py` | Constrained SLSQP weights (`w >= 0, sum(w) = 1`) validated with low pre-treatment MSPE & RMSE |
| **Double Machine Learning** | `Yamini notebook/03_double_ml_econml.ipynb`, `src/dml_estimator.py` | 4-fold cross-fitted DML isolates causal revenue lift from competitor pricing bias |
