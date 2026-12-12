"""
test_metrics.py
-----------------
Basic sanity tests for src/metrics.py using a small synthetic DataFrame.
Run with:  pytest tests/
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import pytest
from src.metrics import (
    kpi_summary, monthly_revenue, top_products,
    top_reps, revenue_by_region, rep_performance_table
)


@pytest.fixture
def sample_df():
    data = {
        "order_id": ["ORD001", "ORD002", "ORD003", "ORD004"],
        "date": pd.to_datetime(["2026-01-05", "2026-01-20", "2026-02-10", "2026-02-15"]),
        "region": ["North", "South", "North", "East"],
        "sales_rep": ["Aarav", "Priya", "Aarav", "Rohan"],
        "product": ["Laptop", "Tablet", "Laptop", "Monitor"],
        "quantity": [1, 2, 1, 3],
        "unit_price": [50000, 15000, 50000, 10000],
        "revenue": [50000, 30000, 50000, 30000],
    }
    df = pd.DataFrame(data)
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df


def test_kpi_summary(sample_df):
    kpis = kpi_summary(sample_df)
    assert kpis["total_revenue"] == 160000
    assert kpis["total_orders"] == 4
    assert kpis["active_reps"] == 3
    assert kpis["total_units"] == 7


def test_kpi_summary_empty():
    empty_df = pd.DataFrame(columns=["revenue", "order_id", "quantity", "sales_rep"])
    kpis = kpi_summary(empty_df)
    assert kpis["total_revenue"] == 0
    assert kpis["total_orders"] == 0


def test_monthly_revenue(sample_df):
    result = monthly_revenue(sample_df)
    assert list(result["month"]) == ["2026-01", "2026-02"]
    assert result.loc[result["month"] == "2026-01", "revenue"].iloc[0] == 80000
    assert result.loc[result["month"] == "2026-02", "revenue"].iloc[0] == 80000


def test_top_products(sample_df):
    result = top_products(sample_df, n=2)
    assert result.iloc[0]["product"] == "Laptop"
    assert result.iloc[0]["revenue"] == 100000


def test_top_reps(sample_df):
    result = top_reps(sample_df, n=1)
    assert result.iloc[0]["sales_rep"] == "Aarav"
    assert result.iloc[0]["revenue"] == 100000


def test_revenue_by_region(sample_df):
    result = revenue_by_region(sample_df)
    north_revenue = result.loc[result["region"] == "North", "revenue"].iloc[0]
    assert north_revenue == 100000


def test_rep_performance_table(sample_df):
    result = rep_performance_table(sample_df)
    aarav_row = result[result["sales_rep"] == "Aarav"].iloc[0]
    assert aarav_row["total_orders"] == 2
    assert aarav_row["units_sold"] == 2
