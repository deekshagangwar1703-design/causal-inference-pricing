# Work Distribution Document

- **Team Lead:** Deeksha Gangwar (`Deeksha`)
- **Members:** Falak Gohil (`falak`), Kanak Vashistha (`kanak`), Yamini (`yamini`)
- **Cycle:** 2 Months (8th to 7th each month)
- **GitHub Rules:**
  - Each member commits to their own branch (`Deeksha`, `falak`, `kanak`, `yamini`).
  - Team Lead merges branches into `main` via Pull Requests.
  - **Mid Review (23rd–30th):** commits on at least **10 distinct days** in the prior 14 days.
  - **Final Review:** commits on **20/20 consecutive days** (zero gaps) before review.
  - **Communication:** reply within **24 hours**; **48 hours** without response is flagged to the mentor and tasks are reassigned.

---

## Month 1 — Project 1: Causal Inference & Synthetic Control Engine for Algorithmic Pricing
- **Repository:** `deekshagangwar1703-design/causal-inference-pricing`

| Week (Dates) | Deeksha (`Deeksha`) | Falak (`falak`) | Kanak (`kanak`) | Yamini (`yamini`) |
| :--- | :--- | :--- | :--- | :--- |
| **Week 1** (8th–15th) | Ingest pricing & transaction data, pre/post split, merge PRs | Build DoWhy DAG and list confounders | Verify donor-pool regions (`treatment == 0` always) | Map outcome, treatment, and covariates for DML |
| **Week 2** (16th–22nd) | Align shared schema, update `README.md`, prep Mid Review | Run `identify_effect()` and baseline estimate | Fit Synthetic Control weights + pre-treatment **MSPE** | Fit initial **DML** estimator (`econml`) |
| **Week 3** (23rd–29th) | Combine evaluation tables, merge PRs | Run DoWhy refutation checks | Run placebo tests across donor regions | Estimate **ATE** and **CATE** + cross-validation |
| **Week 4** (30th–6th) | Final repo cleanup, executive report, merge PRs | Document causal assumptions & limits | Plot actual vs. synthetic revenue trajectories | Wire what-if simulator into Streamlit/Dash app |

### Month 1 Checkpoints
- **Mid Review (End of Week 2):** DoWhy DAG validated, synthetic baseline tracks pre-treatment trend, initial estimator runs.
- **Final Review (End of Week 4):** Interactive simulation app, robustness checks, final pricing lift report.

---

## Month 2 — Project 2: Deep Graph Network Analytics for Syndicated Fraud Detection
- **Repository:** Create on the **8th** of Month 2 (selected from project list #3).

| Week (Dates) | Deeksha (`Deeksha`) | Falak (`falak`) | Kanak (`kanak`) | Yamini (`yamini`) |
| :--- | :--- | :--- | :--- | :--- |
| **Week 1** (8th–15th) | Clean transactions & entity metadata, merge PRs | Design nodes/edges property graph schema | Load graph into Neo4j / Neptune | Sanity-check IDs, duplicates, and missing links |
| **Week 2** (16th–22nd) | Track Mid Review checklist, update `README.md` | Compute degree, betweenness, shortest paths | Run Louvain / Leiden community detection | Generate GraphSAGE / Node2Vec embeddings |
| **Week 3** (23rd–29th) | Validate splits (no entity leakage), merge PRs | Run TrustRank / Personalized PageRank | Detect circular fund-flow cycles | Train XGBoost on graph embeddings |
| **Week 4** (30th–6th) | Compile fraud taxonomy report, final merge | Export cluster summaries for investigators | Build Cytoscape.js / Linkurious cluster view | Build FastAPI risk-score endpoint |

### Month 2 Checkpoints
- **Mid Review (End of Week 2):** Persistent property graph live, embeddings validated, initial clusters found.
- **Final Review (End of Week 4):** Model + API working, investigator cluster view live, fraud taxonomy report
 ## Reassignment Log (Update Only If Needed)

| Date | Project / Week | Change | Reason |
| :--- | :--- | :--- | :--- |
| 2026-12-12 | Project 1 / Week 1 | Deeksha temporarily covering Falak's DoWhy DAG tasks | Falak admitted to hospital |

| 2026-12-14 | Project 1 / Week 1 | Falak recovered and resumed her DoWhy tasks | Falak discharged from hospital |
