# Mid-Project Review Summary (End of Week 2)
**Project:** Causal Inference & Synthetic Control Engine for Algorithmic Pricing  
**Group:** Group No - 06 (Deeksha, Falak, Kanak, Yamini)  
**Repository:** https://github.com/deekshagangwar1703-design/causal-inference-pricing

---

## 1. Mid-Project Review Readiness Checklist
- [x] **Causal Directed Acyclic Graphs (DAGs) Mapped & Validated:** Constructed in DoWhy (`falak:notebooks/01_causal_dag_dowhy.ipynb`, `src/falak_dowhy_week1.py`), identifying `Competitor_Price` as the primary observed confounder and `Price`/`Units_Sold` as post-treatment mediators. Validated using `random_common_cause`, `placebo_treatment_refuter`, and `data_subset_refuter`.
- [x] **Synthetic Control Baselines Matching Historical Treated Trajectories:** Implemented constrained SLSQP optimization (`w >= 0`, `sum(w) = 1`) across donor regions (`Region_B`, `Region_C`, `Region_D`) to match `Region_A`'s pre-treatment baseline (`Date < 2026-11-12`) and validated fit using pre-treatment MSPE and RMSE (`kanak:notebooks/02_synthetic_control.ipynb`, `src/synthetic_control_opt.py`, `src/mspe_metrics.py`).
- [x] **Initial Treatment Effect Estimators Functioning:** Built both Synthetic Control post-treatment counterfactual revenue lift (`src/week2_counterfactual_lift.py`) and 4-fold cross-fitted Double Machine Learning (`DML`) estimators (`Yamini notebook/03_double_ml_econml.ipynb`, `src/dml_estimator.py`) adjusting for `Competitor_Price`.

---

## 2. Repository Structure & Collaboration Log
- **Active Branches:** `main`, `Deeksha`, `falak`, `kanak`, `Yamini`
- **Core Modules (`src/`):** `config.py`, `data_loader.py`, `split_periods.py`, `synthetic_control_opt.py`, `mspe_metrics.py`, `dml_estimator.py`, `week2_counterfactual_lift.py`
- **Documentation (`docs/`):** `work_distribution.md`, `mid_project_report.md`
-
