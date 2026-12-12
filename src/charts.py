"""
charts.py
----------
Every function here takes cleaned/aggregated data and returns a
Plotly figure. Keeping chart code separate from page code makes
it easy to reuse the same chart on multiple pages.
"""

import plotly.express as px
import plotly.graph_objects as go


def revenue_trend_chart(monthly_df):
    fig = px.line(
        monthly_df, x="month", y="revenue",
        markers=True, title="Monthly Revenue Trend"
    )
    fig.update_layout(xaxis_title="Month", yaxis_title="Revenue (₹)")
    return fig


def top_products_chart(top_products_df):
    fig = px.bar(
        top_products_df, x="revenue", y="product",
        orientation="h", title="Top Products by Revenue",
        color="revenue", color_continuous_scale="Blues"
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    return fig


def region_revenue_chart(region_df):
    fig = px.bar(
        region_df, x="region", y="revenue",
        title="Revenue by Region", color="region"
    )
    return fig


def region_share_pie(region_df):
    fig = px.pie(
        region_df, names="region", values="revenue",
        title="Revenue Share by Region", hole=0.4
    )
    return fig


def rep_leaderboard_chart(top_reps_df):
    fig = px.bar(
        top_reps_df, x="revenue", y="sales_rep",
        orientation="h", title="Top Sales Reps by Revenue",
        color="revenue", color_continuous_scale="Greens"
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    return fig


def region_month_heatmap(pivot_df):
    fig = go.Figure(data=go.Heatmap(
        z=pivot_df.values,
        x=pivot_df.columns,
        y=pivot_df.index,
        colorscale="YlOrRd"
    ))
    fig.update_layout(title="Revenue Heatmap: Month vs Region")
    return fig


def forecast_chart(history_df, forecast_df):
    """
    history_df: columns ['month', 'revenue'] — actuals
    forecast_df: columns ['month', 'revenue'] — predicted values
    """
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=history_df["month"], y=history_df["revenue"],
        mode="lines+markers", name="Actual"
    ))
    fig.add_trace(go.Scatter(
        x=forecast_df["month"], y=forecast_df["revenue"],
        mode="lines+markers", name="Forecast",
        line=dict(dash="dash")
    ))
    fig.update_layout(title="Revenue Forecast (Next 3 Months)",
                       xaxis_title="Month", yaxis_title="Revenue (₹)")
    return fig
