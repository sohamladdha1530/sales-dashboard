"""
1_Overview.py
--------------
Overview page: revenue trend + top products + top regions at a glance.
"""

import streamlit as st
from src.filters import apply_filters
from src.metrics import monthly_revenue, top_products, revenue_by_region
from src.charts import revenue_trend_chart, top_products_chart, region_share_pie
from src.state import get_active_dataframe, show_data_source_badge

st.set_page_config(page_title="Overview", page_icon="📈", layout="wide")
st.title("📈 Overview")

df = get_active_dataframe()
show_data_source_badge()
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches the current filters.")
    st.stop()

st.subheader("Revenue Trend")
monthly_df = monthly_revenue(filtered_df)
st.plotly_chart(revenue_trend_chart(monthly_df), use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 5 Products")
    products_df = top_products(filtered_df, n=5)
    st.plotly_chart(top_products_chart(products_df), use_container_width=True)

with col2:
    st.subheader("Revenue Share by Region")
    region_df = revenue_by_region(filtered_df)
    st.plotly_chart(region_share_pie(region_df), use_container_width=True)
