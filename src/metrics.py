"""
metrics.py
-----------
Pure functions that turn cleaned sales data into KPIs and
aggregated tables. No Streamlit code here on purpose — this
keeps the logic testable (see tests/test_metrics.py).
"""

import pandas as pd


def kpi_summary(df: pd.DataFrame) -> dict:
    """Top-line numbers shown as KPI cards on the Overview page."""
    if df.empty:
        return {
            "total_revenue": 0, "total_orders": 0,
            "avg_order_value": 0, "total_units": 0,
            "active_reps": 0,
        }

    return {
        "total_revenue": round(df["revenue"].sum(), 2),
        "total_orders": df["order_id"].nunique(),
        "avg_order_value": round(df["revenue"].mean(), 2),
        "total_units": int(df["quantity"].sum()),
        "active_reps": df["sales_rep"].nunique(),
    }


def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue grouped by calendar month, sorted chronologically."""
    out = (
        df.groupby("month", as_index=False)["revenue"]
        .sum()
        .sort_values("month")
        .reset_index(drop=True)
    )
    return out


def revenue_growth(df: pd.DataFrame) -> pd.DataFrame:
    """Month-over-month % growth in revenue."""
    m = monthly_revenue(df)
    m["growth_pct"] = m["revenue"].pct_change().round(4) * 100
    return m


def top_products(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return (
        df.groupby("product", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(n)
        .reset_index(drop=True)
    )


def top_reps(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return (
        df.groupby("sales_rep", as_index=False)
        .agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"))
        .sort_values("revenue", ascending=False)
        .head(n)
        .reset_index(drop=True)
    )


def revenue_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("region", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .reset_index(drop=True)
    )


def region_monthly_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Pivot table: rows = month, columns = region, values = revenue. Used for heatmaps."""
    pivot = df.pivot_table(
        index="month", columns="region", values="revenue", aggfunc="sum", fill_value=0
    )
    return pivot.sort_index()


def rep_performance_table(df: pd.DataFrame) -> pd.DataFrame:
    """Detailed per-rep table for the Rep Performance page."""
    out = df.groupby("sales_rep", as_index=False).agg(
        total_revenue=("revenue", "sum"),
        total_orders=("order_id", "nunique"),
        avg_order_value=("revenue", "mean"),
        units_sold=("quantity", "sum"),
    )
    out["avg_order_value"] = out["avg_order_value"].round(2)
    out["total_revenue"] = out["total_revenue"].round(2)
    return out.sort_values("total_revenue", ascending=False).reset_index(drop=True)
