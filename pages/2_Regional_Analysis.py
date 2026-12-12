"""
2_Regional_Analysis.py
------------------------
Region-level breakdown: revenue by region, month vs region heatmap,
and a detailed table.
"""

import streamlit as st
from src.filters import apply_filters
from src.metrics import revenue_by_region, region_monthly_matrix
from src.charts import region_revenue_chart, region_month_heatmap
from src.state import get_active_dataframe, show_data_source_badge

st.set_page_config(page_title="Regional Analysis", page_icon="🗺️", layout="wide")
st.title("🗺️ Regional Analysis")

df = get_active_dataframe()
show_data_source_badge()
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches the current filters.")
    st.stop()

st.subheader("Revenue by Region")
region_df = revenue_by_region(filtered_df)
st.plotly_chart(region_revenue_chart(region_df), use_container_width=True)

st.subheader("Revenue Heatmap: Month vs Region")
pivot_df = region_monthly_matrix(filtered_df)
st.plotly_chart(region_month_heatmap(pivot_df), use_container_width=True)

st.subheader("Regional Summary Table")
st.dataframe(region_df.style.format({"revenue": "₹{:,.0f}"}), use_container_width=True)
