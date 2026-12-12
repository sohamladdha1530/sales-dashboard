"""
app.py
-------
Home page of the Sales Performance Analytics Dashboard.
Run with:  streamlit run app.py
"""

import streamlit as st
from src.data_loader import load_data
from src.filters import apply_filters
from src.metrics import kpi_summary
from src.charts import revenue_trend_chart
from src.metrics import monthly_revenue
from src.state import get_active_dataframe, set_active_dataframe, reset_to_sample_data, show_data_source_badge

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Performance Analytics Dashboard")
st.caption("Use the sidebar to filter data, and the pages on the left to explore deeper insights.")

# --- Data source: default sample data, or upload your own ---
uploaded_file = st.sidebar.file_uploader("Upload your own sales CSV (optional)", type=["csv"])

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file=uploaded_file)
        set_active_dataframe(df, source_name=uploaded_file.name)
    except (FileNotFoundError, ValueError) as e:
        st.error(str(e))
        st.stop()
else:
    df = get_active_dataframe()

if st.sidebar.button("↺ Reset to sample data"):
    reset_to_sample_data()
    st.rerun()

show_data_source_badge()

filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches the current filters. Try widening your date range or selections.")
    st.stop()

# --- KPI Cards ---
kpis = kpi_summary(filtered_df)
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Revenue", f"₹{kpis['total_revenue']:,.0f}")
col2.metric("Total Orders", f"{kpis['total_orders']:,}")
col3.metric("Avg Order Value", f"₹{kpis['avg_order_value']:,.0f}")
col4.metric("Units Sold", f"{kpis['total_units']:,}")
col5.metric("Active Reps", f"{kpis['active_reps']}")

st.divider()

# --- Quick revenue trend preview ---
st.subheader("Revenue Trend")
monthly_df = monthly_revenue(filtered_df)
st.plotly_chart(revenue_trend_chart(monthly_df), use_container_width=True)

st.info("Go to **Overview**, **Regional Analysis**, **Rep Performance**, or **Forecasting** in the sidebar for deeper breakdowns.")

with st.expander("Preview filtered data"):
    st.dataframe(filtered_df.head(50), use_container_width=True)
