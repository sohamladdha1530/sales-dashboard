"""
state.py
----------
Manages which dataset is "active" across the whole app (Home + all pages).

Streamlit runs each page in pages/ as an independent script, so a file
uploaded on one page is NOT automatically visible on another page unless
we explicitly store it in st.session_state, which persists across page
navigation within the same browser session.

Usage:
    On the Home page (app.py): call set_active_dataframe(df) after an upload.
    On every page: call get_active_dataframe() instead of load_data() directly.
"""

import streamlit as st
from src.data_loader import load_data


def get_active_dataframe():
    """
    Returns the dataset the whole app should currently use:
    - If the user uploaded a file (stored earlier via set_active_dataframe), use that.
    - Otherwise, fall back to the default sample CSV.
    """
    if "sales_df" in st.session_state and st.session_state["sales_df"] is not None:
        return st.session_state["sales_df"]

    df = load_data()
    st.session_state["sales_df"] = df
    st.session_state["data_source"] = "Sample data (default)"
    return df


def set_active_dataframe(df, source_name: str):
    """Call this after loading an uploaded file to make it active app-wide."""
    st.session_state["sales_df"] = df
    st.session_state["data_source"] = source_name


def reset_to_sample_data():
    """Clears the uploaded data and falls back to the default sample CSV."""
    if "sales_df" in st.session_state:
        del st.session_state["sales_df"]
    if "data_source" in st.session_state:
        del st.session_state["data_source"]


def show_data_source_badge():
    """Shows which dataset is currently active, in the sidebar, on every page."""
    source = st.session_state.get("data_source", "Sample data (default)")
    st.sidebar.caption(f"📁 Active dataset: **{source}**")
