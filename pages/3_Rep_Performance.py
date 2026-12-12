"""
3_Rep_Performance.py
----------------------
Sales rep leaderboard and detailed per-rep performance table.
"""

import streamlit as st
from src.filters import apply_filters
from src.metrics import top_reps, rep_performance_table
from src.charts import rep_leaderboard_chart
from src.state import get_active_dataframe, show_data_source_badge

st.set_page_config(page_title="Rep Performance", page_icon="🏆", layout="wide")
st.title("🏆 Rep Performance")

df = get_active_dataframe()
show_data_source_badge()
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches the current filters.")
    st.stop()

st.subheader("Top 5 Sales Reps by Revenue")
top_reps_df = top_reps(filtered_df, n=5)
st.plotly_chart(rep_leaderboard_chart(top_reps_df), use_container_width=True)

st.subheader("Full Rep Performance Table")
perf_df = rep_performance_table(filtered_df)
st.dataframe(
    perf_df.style.format({
        "total_revenue": "₹{:,.0f}",
        "avg_order_value": "₹{:,.0f}",
    }),
    use_container_width=True
)
