
import pandas as pd
import plotly.express as px
import streamlit as st

from utils.helpers import (
    find_column,
    safe_numeric,
    chart_theme,
    show_chart
)


CHART_COLORS = [
    "#8B5CF6",
    "#38BDF8",
    "#2DD4BF",
    "#F59E0B",
    "#EC4899",
    "#6366F1"
]


def render_bar_chart(
    df,
    x_candidates,
    y_candidates,
    title,
    top_n=10,
    horizontal=False
):
    if df is None or df.empty:
        st.info("No data available for this chart.")
        return

    x_column = find_column(df, x_candidates)
    y_column = find_column(df, y_candidates)

    if x_column is None or y_column is None:
        st.warning(f"Required columns not found for: {title}")
        return

    chart_df = df[[x_column, y_column]].copy()
    chart_df[y_column] = safe_numeric(chart_df[y_column])
    chart_df = chart_df.dropna()

    if chart_df.empty:
        st.info("No valid numeric values available.")
        return

    chart_df = chart_df.nlargest(top_n, y_column)

    if horizontal:
        fig = px.bar(
            chart_df.sort_values(y_column),
            x=y_column,
            y=x_column,
            orientation="h",
            title=title,
            color_discrete_sequence=CHART_COLORS
        )
    else:
        fig = px.bar(
            chart_df,
            x=x_column,
            y=y_column,
            title=title,
            color_discrete_sequence=CHART_COLORS
        )

    fig.update_traces(
        marker_line_width=0,
        hovertemplate="%{x}: %{y:,.0f}<extra></extra>"
    )

    show_chart(fig, height=450)


def render_line_chart(
    df,
    x_candidates,
    y_candidates,
    title
):
    if df is None or df.empty:
        st.info("No data available for this chart.")
        return

    x_column = find_column(df, x_candidates)
    y_column = find_column(df, y_candidates)

    if x_column is None or y_column is None:
        st.warning(f"Required columns not found for: {title}")
        return

    chart_df = df[[x_column, y_column]].copy()
    chart_df[y_column] = safe_numeric(chart_df[y_column])
    chart_df = chart_df.dropna()

    if chart_df.empty:
        st.info("No valid data available.")
        return

    chart_df = chart_df.sort_values(x_column)

    fig = px.line(
        chart_df,
        x=x_column,
        y=y_column,
        title=title,
        markers=True,
        color_discrete_sequence=["#38BDF8"]
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8)
    )

    show_chart(fig, height=420)


def render_donut_chart(
    df,
    label_candidates,
    value_candidates,
    title
):
    if df is None or df.empty:
        st.info("No data available for this chart.")
        return

    label_column = find_column(df, label_candidates)
    value_column = find_column(df, value_candidates)

    if label_column is None or value_column is None:
        st.warning(f"Required columns not found for: {title}")
        return

    chart_df = df[[label_column, value_column]].copy()
    chart_df[value_column] = safe_numeric(chart_df[value_column])
    chart_df = chart_df.dropna()

    if chart_df.empty:
        st.info("No valid data available.")
        return

    fig = px.pie(
        chart_df,
        names=label_column,
        values=value_column,
        title=title,
        hole=0.62,
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent",
        marker=dict(line=dict(color="#0B1020", width=2))
    )

    show_chart(fig, height=430)


def render_scatter_chart(
    df,
    x_candidates,
    y_candidates,
    title
):
    if df is None or df.empty:
        st.info("No data available for this chart.")
        return

    x_column = find_column(df, x_candidates)
    y_column = find_column(df, y_candidates)

    if x_column is None or y_column is None:
        st.warning(f"Required columns not found for: {title}")
        return

    chart_df = df[[x_column, y_column]].copy()
    chart_df[x_column] = safe_numeric(chart_df[x_column])
    chart_df[y_column] = safe_numeric(chart_df[y_column])
    chart_df = chart_df.dropna()

    if chart_df.empty:
        st.info("No valid numeric data available.")
        return

    fig = px.scatter(
        chart_df,
        x=x_column,
        y=y_column,
        title=title,
        color_discrete_sequence=["#8B5CF6"],
        opacity=0.75
    )

    fig.update_traces(marker=dict(size=9))

    show_chart(fig, height=430)
