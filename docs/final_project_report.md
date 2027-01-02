# Final Executive Report: Causal Inference & Synthetic Control Pricing Engine
**Project:** Project 1 — Causal Inference & Synthetic Control Engine for Algorithmic Pricing  
**Team:** Group No - 06 (Deeksha Gangwar — Team Lead, Falak, Kanak, Yamini)  
**Batch:** Data Analytics Batch 21.1 | Zaalima Development Pvt. Ltd.  

---

## 1. Executive Summary
Traditional A/B testing breaks down in interconnected regional marketplaces due to competitor price reactions and spillover effects. Our team built an end-to-end **Causal Inference & Synthetic Control Engine** combining **DoWhy Causal DAGs**, **Constrained Synthetic Control (`SLSQP`)**, **Cross-Fitted Double Machine Learning (`DML`)**, and an interactive **Streamlit What-If Pricing Simulator** (`app/Pricing_simulator_v2.py`).

## 2. Key Technical Findings
- **Confounder Identification & Refutation (`DoWhy`):** Mapped `Competitor_Price` as a primary confounder affecting both `Price` and `Revenue`. Verified causal stability across Random Common Cause, Placebo Treatment, 80% Data Subset, Unobserved Common Cause, and 50x Bootstrap refutations.
- **Counterfactual Baseline & Lift (`Synthetic Control`):** Constructed a synthetic `Region_A` counterfactual using non-negative donor weights (`Region_B`, `Region_C`, `Region_D`) validated via low pre-treatment `MSPE` and `RMSE` prior to `2026-11-12`. Placebo-in-space (`Region_B`), placebo-in-time (`2026-11-05`), and leave-one-donor-out checks confirmed zero false positives.
- **Unbiased ATE & Subgroup CATE (`Double Machine Learning`):** 3-fold and 5-fold cross-fitted DML isolated the true Average Treatment Effect (`ATE`) and revealed stronger Conditional Average Treatment Effect (`CATE`) lift during **High Competitor Price** periods compared to **Low Competitor Price** periods.

## 3. Actionable Pricing Strategy Recommendations
1. **Deploy Dynamic Pricing in High-Competitor-Price Windows:** Subgroup `CATE` shows higher revenue elasticity when competitors price high—prioritize algorithmic price adjustments in these market tiers.
2. **Monitor Synthetic Control Baselines Weekly:** Track ongoing `Region_A` revenue against the weighted donor baseline (`Region_B`, `Region_C`, `Region_D`) to detect demand shifts early without running disruptive holdout experiments.
3. **Use the Interactive Streamlit Simulator (`app/Pricing_simulator_v2.py`):** Product managers can test price and competitor scenarios before rolling out regional promotions.
4.
