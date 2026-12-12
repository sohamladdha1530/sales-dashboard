"""
filters.py
-----------
Renders the sidebar filter widgets (date range, region, product)
and returns the filtered DataFrame. Called at the top of every page
so filters stay consistent across the whole app.
"""

import streamlit as st
import pandas as pd


def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Filters")

    # --- Date range ---
    min_date = df["date"].min().date()
    max_date = df["date"].max().date()
    date_range = st.sidebar.date_input(
        "Date range", value=(min_date, max_date),
        min_value=min_date, max_value=max_date
    )
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

    # --- Region ---
    regions = sorted(df["region"].unique())
    selected_regions = st.sidebar.multiselect("Region", regions, default=regions)

    # --- Product ---
    products = sorted(df["product"].unique())
    selected_products = st.sidebar.multiselect("Product", products, default=products)

    # --- Sales Rep ---
    reps = sorted(df["sales_rep"].unique())
    selected_reps = st.sidebar.multiselect("Sales Rep", reps, default=reps)

    filtered = df[
        (df["date"].dt.date >= start_date) &
        (df["date"].dt.date <= end_date) &
        (df["region"].isin(selected_regions)) &
        (df["product"].isin(selected_products)) &
        (df["sales_rep"].isin(selected_reps))
    ]

    st.sidebar.caption(f"{len(filtered)} of {len(df)} rows match current filters")

    return filtered
