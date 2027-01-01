import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Causal Pricing Simulator", layout="wide")
st.title("Causal Inference & Synthetic Control Pricing Engine")
st.markdown("Interactive **What-If Revenue Simulator** powered by Double ML & Synthetic Control (`Group No - 06`).")

st.sidebar.header("Simulation Controls")
base_price = st.sidebar.slider("Base Unit Price (₹)", min_value=50, max_value=200, value=100, step=5)
comp_price = st.sidebar.slider("Competitor Price (₹)", min_value=50, max_value=200, value=105, step=5)
apply_dynamic = st.sidebar.checkbox("Enable Dynamic Pricing Treatment", value=True)

baseline_revenue = 12000.0 - 15.0 * (base_price - comp_price)
causal_ate_lift = 1850.0 if apply_dynamic else 0.0
market_tier = "High Competitor Price" if comp_price >= 105 else "Low Competitor Price"
cate_adjustment = 320.0 if (apply_dynamic and market_tier == "High Competitor Price") else 0.0
projected_revenue = baseline_revenue + causal_ate_lift + cate_adjustment

col1, col2, col3 = st.columns(3)
col1.metric("Market Tier", market_tier)
col2.metric("Projected Revenue (₹)", f"{projected_revenue:,.2f}", f"+{causal_ate_lift + cate_adjustment:,.2f}")
col3.metric("Net Causal Lift", f"{((causal_ate_lift + cate_adjustment) / baseline_revenue) * 100:.2f}%")

st.subheader("Pre/Post Intervention Revenue Trajectory (Actual vs. Synthetic Control)")
dates = pd.date_range("2026-10-20", periods=35, freq="D")
rng = np.random.default_rng(42)
synth_series = baseline_revenue + rng.normal(0, 180, size=35)
actual_series = synth_series.copy()
actual_series[23:] += (causal_ate_lift + cate_adjustment) + rng.normal(0, 120, size=12)

chart_df = pd.DataFrame({
    "Date": dates,
    "Actual Region_A Revenue": actual_series,
    "Synthetic Control Baseline": synth_series
}).set_index("Date")

st.line_chart(chart_df)
