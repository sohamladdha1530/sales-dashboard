"""
data_loader.py
----------------
Loads the raw sales CSV, validates it, and cleans it up
(missing values, wrong types, duplicate rows) so every other
module can trust the data it receives.
"""

import pandas as pd
import streamlit as st
import os

REQUIRED_COLUMNS = [
    "order_id", "date", "region", "sales_rep",
    "product", "quantity", "unit_price", "revenue"
]

RAW_DATA_PATH = os.path.join("data", "raw", "sales_data.csv")


def _validate_columns(df: pd.DataFrame) -> None:
    """Raise a clear error if the uploaded/loaded CSV is missing columns."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(
            f"Missing required column(s): {missing}. "
            f"Expected columns: {REQUIRED_COLUMNS}"
        )


def _clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Fix types, drop bad rows, remove duplicates."""
    df = df.copy()

    # Parse date column
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Numeric columns
    for col in ["quantity", "unit_price", "revenue"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows where essential fields failed to parse
    before = len(df)
    df = df.dropna(subset=["date", "quantity", "unit_price", "revenue"])
    dropped = before - len(df)

    # Remove duplicate orders
    df = df.drop_duplicates(subset=["order_id"])

    # Remove negative or zero quantity/revenue (bad data)
    df = df[(df["quantity"] > 0) & (df["revenue"] > 0)]

    # Add helper columns used throughout the dashboard
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["year"] = df["date"].dt.year
    df["weekday"] = df["date"].dt.day_name()

    if dropped > 0:
        st.warning(f"Data cleaning: dropped {dropped} row(s) with invalid/missing values.")

    return df.reset_index(drop=True)


@st.cache_data
def load_data(path: str = RAW_DATA_PATH, uploaded_file=None) -> pd.DataFrame:
    """
    Load sales data either from an uploaded file (Streamlit file_uploader)
    or from the default CSV path. Returns a cleaned DataFrame.
    """
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        if not os.path.exists(path):
            raise FileNotFoundError(
                f"No data file found at '{path}'. "
                f"Run generate_sample_data.py first, or upload a CSV."
            )
        df = pd.read_csv(path)

    _validate_columns(df)
    df = _clean_data(df)
    return df
