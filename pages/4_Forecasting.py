"""
4_Forecasting.py
------------------
Simple revenue forecast for the next 3 months using linear regression
on historical monthly totals. Intentionally simple — this is meant to
demonstrate the concept.
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

from src.filters import apply_filters
from src.metrics import monthly_revenue
from src.charts import forecast_chart
from src.state import get_active_dataframe, show_data_source_badge

st.set_page_config(page_title="Forecasting", page_icon="🔮", layout="wide")
st.title("🔮 Revenue Forecasting")
st.caption("A simple linear trend model — good for demonstrating the concept — demo model ")

df = get_active_dataframe()
show_data_source_badge()
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches the current filters.")
    st.stop()

monthly_df = monthly_revenue(filtered_df)

if len(monthly_df) < 3:
    st.info("Need at least 3 months of data to generate a forecast. Widen your date filter.")
    st.stop()

# --- Fit linear regression on month index -> revenue ---
monthly_df = monthly_df.reset_index(drop=True)
X = np.arange(len(monthly_df)).reshape(-1, 1)
y = monthly_df["revenue"].values

model = LinearRegression()
model.fit(X, y)

n_future = 3
future_X = np.arange(len(monthly_df), len(monthly_df) + n_future).reshape(-1, 1)
predictions = model.predict(future_X)
predictions = np.clip(predictions, a_min=0, a_max=None)  # revenue can't be negative

# Build future month labels (YYYY-MM)
last_period = pd.Period(monthly_df["month"].iloc[-1], freq="M")
future_months = [(last_period + i).strftime("%Y-%m") for i in range(1, n_future + 1)]

forecast_df = pd.DataFrame({"month": future_months, "revenue": predictions})

st.plotly_chart(forecast_chart(monthly_df, forecast_df), use_container_width=True)

col1, col2, col3 = st.columns(3)
for col, row in zip([col1, col2, col3], forecast_df.itertuples()):
    col.metric(f"Forecast: {row.month}", f"₹{row.revenue:,.0f}")

with st.expander("How this works"):
    st.write(
        "This model fits a straight line (linear regression) through your "
        "historical monthly revenue totals, then extends that line 3 months "
        "into the future. It captures the overall trend. "
        
    )
