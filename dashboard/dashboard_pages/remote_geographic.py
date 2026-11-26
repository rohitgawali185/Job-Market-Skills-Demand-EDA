
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.helpers import (
    hero_section,
    section_heading,
    metric_card,
    show_chart,
    show_table,
    format_number
)


def show(data):

    hero_section(
        eyebrow="WORKPLACE & LOCATION INTELLIGENCE",
        title="Remote & Geographic Analysis",
        description=(
            "Explore remote work opportunities, geographic job demand "
            "and the distribution of hiring activity across locations."
        )
    )

    # LOAD DATA
    geo_df = data.get("geographic_job_demand_insights")

    if geo_df is None or geo_df.empty:
        st.warning("Geographic job demand dataset is unavailable.")
        return

    st.markdown("---")

    # REMOTE KPI
    section_heading(
        eyebrow="REMOTE WORK INDICATORS",
        title="Remote Job Market Overview"
    )

    kpi_df = data.get("final_job_market_kpi_summary")

    remote_jobs = 0
    total_jobs = 0

    if kpi_df is not None and not kpi_df.empty:
        if {"KPI", "Value"}.issubset(kpi_df.columns):

            kpi_values = dict(
                zip(kpi_df["KPI"], kpi_df["Value"])
            )

            remote_jobs = kpi_values.get(
                "Remote Job Postings",
                0
            )

            total_jobs = kpi_values.get(
                "Total Job Postings",
                0
            )

    try:
        remote_jobs = float(remote_jobs)
        total_jobs = float(total_jobs)
        remote_percentage = (
            remote_jobs / total_jobs * 100
            if total_jobs > 0 else 0
        )
    except (TypeError, ValueError):
        remote_percentage = 0

    columns = st.columns(3)

    metrics = [
        (
            "Remote Job Postings",
            format_number(remote_jobs),
            "Remote opportunities",
            "⌂"
        ),
        (
            "Total Job Postings",
            format_number(total_jobs),
            "Overall dataset records",
            "▦"
        ),
        (
            "Remote Job Share",
            f"{remote_percentage:.2f}%",
            "Share of total postings",
            "◎"
        )
    ]

    for column, metric in zip(columns, metrics):
        with column:
            metric_card(
                label=metric[0],
                value=metric[1],
                note=metric[2],
                icon=metric[3]
            )

    st.markdown("---")

    # GEOGRAPHIC COLUMN DETECTION
    section_heading(
        eyebrow="GEOGRAPHIC JOB DISTRIBUTION",
        title="Location-wise Hiring Demand"
    )

    categorical_columns = geo_df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    numeric_columns = geo_df.select_dtypes(
        include="number"
    ).columns.tolist()

    location_column = next(
        (
            column for column in geo_df.columns
            if any(
                keyword in column.lower()
                for keyword in [
                    "location",
                    "city",
                    "state",
                    "country",
                    "region"
                ]
            )
        ),
        categorical_columns[0] if categorical_columns else None
    )

    demand_column = next(
        (
            column for column in numeric_columns
            if any(
                keyword in column.lower()
                for keyword in [
                    "job",
                    "posting",
                    "demand",
                    "count"
                ]
            )
        ),
        numeric_columns[0] if numeric_columns else None
    )

    if location_column is None or demand_column is None:
        st.warning(
            "Could not identify location and job demand columns."
        )
        show_table(geo_df)
        return

    chart_df = geo_df.copy()

    chart_df[demand_column] = pd.to_numeric(
        chart_df[demand_column],
        errors="coerce"
    )

    chart_df = chart_df.dropna(
        subset=[location_column, demand_column]
    )

    if chart_df.empty:
        st.warning("No valid geographic records found.")
        return

    # FILTER
    top_n = st.slider(
        "Number of locations to display",
        min_value=5,
        max_value=min(30, len(chart_df)),
        value=min(15, len(chart_df))
    )

    top_locations = chart_df.nlargest(
        top_n,
        demand_column
    )

    st.markdown("---")

    # TOP LOCATIONS
    section_heading(
        eyebrow="LOCATION RANKING",
        title=f"Top {top_n} Locations by Job Demand"
    )

    fig = px.bar(
        top_locations.sort_values(demand_column),
        x=demand_column,
        y=location_column,
        orientation="h",
        title="Geographic Job Demand",
        color_discrete_sequence=["#38BDF8"]
    )

    show_chart(fig, height=580)

    st.markdown("---")

    # DISTRIBUTION
    section_heading(
        eyebrow="MARKET CONCENTRATION",
        title="Job Demand Distribution"
    )

    fig = px.pie(
        top_locations,
        names=location_column,
        values=demand_column,
        hole=0.60,
        title="Share Across Selected Top Locations",
        color_discrete_sequence=[
            "#8B5CF6",
            "#38BDF8",
            "#2DD4BF",
            "#F59E0B",
            "#EC4899",
            "#6366F1"
        ]
    )

    show_chart(fig, height=470)

    st.markdown("---")

    # DATA TABLE
    section_heading(
        eyebrow="GEOGRAPHIC DATA EXPLORER",
        title="Location-wise Details"
    )

    show_table(
        top_locations.reset_index(drop=True),
        height=450
    )

    st.download_button(
        label="Download Geographic Analysis CSV",
        data=top_locations.to_csv(index=False).encode("utf-8-sig"),
        file_name="jobscope_geographic_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "Remote job metrics are sourced from the project KPI summary. "
        "Geographic analysis reflects the available processed dataset."
    )
