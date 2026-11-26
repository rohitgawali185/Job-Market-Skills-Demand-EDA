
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
        eyebrow="COMPENSATION INTELLIGENCE",
        title="Salary Analysis",
        description=(
            "Explore salary distributions, experience-level compensation "
            "and salary differences across the job market."
        )
    )

    # LOAD DATA
    salary_df = data.get("experience_salary_summary")

    if salary_df is None or salary_df.empty:
        st.warning("Experience salary dataset is unavailable.")
        return

    required_columns = {
        "formatted_experience_level",
        "Job_Count",
        "Average_Salary",
        "Median_Salary",
        "Minimum_Salary",
        "Maximum_Salary"
    }

    if not required_columns.issubset(salary_df.columns):
        st.error("Expected salary columns are missing.")
        st.write("Available columns:", salary_df.columns.tolist())
        return

    chart_df = salary_df.copy()

    numeric_columns = [
        "Job_Count",
        "Average_Salary",
        "Median_Salary",
        "Minimum_Salary",
        "Maximum_Salary"
    ]

    for column in numeric_columns:
        chart_df[column] = pd.to_numeric(
            chart_df[column],
            errors="coerce"
        )

    chart_df = chart_df.dropna(
        subset=["Average_Salary", "Median_Salary"]
    )

    if chart_df.empty:
        st.warning("No valid salary records available.")
        return

    # FILTER
    section_heading(
        eyebrow="ANALYSIS CONTROLS",
        title="Experience Level Selection"
    )

    experience_levels = chart_df[
        "formatted_experience_level"
    ].dropna().unique().tolist()

    selected_levels = st.multiselect(
        "Select experience levels",
        options=experience_levels,
        default=experience_levels
    )

    filtered_df = chart_df[
        chart_df["formatted_experience_level"].isin(
            selected_levels
        )
    ].copy()

    if filtered_df.empty:
        st.info("Select at least one experience level.")
        return

    st.markdown("---")

    # KPI
    section_heading(
        eyebrow="SALARY MARKET INDICATORS",
        title="Compensation Overview"
    )

    average_salary = filtered_df["Average_Salary"].mean()
    median_salary = filtered_df["Median_Salary"].median()
    highest_salary = filtered_df["Maximum_Salary"].max()
    total_jobs = filtered_df["Job_Count"].sum()

    columns = st.columns(4)

    metrics = [
        (
            "Average Salary",
            format_number(average_salary, 1),
            "Dataset Units",
            "◈"
        ),
        (
            "Median Salary",
            format_number(median_salary, 1),
            "Dataset Units",
            "◈"
        ),
        (
            "Highest Maximum",
            format_number(highest_salary, 1),
            "Dataset Units",
            "✦"
        ),
        (
            "Job Records",
            format_number(total_jobs),
            "Selected experience levels",
            "▦"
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

    # AVERAGE VS MEDIAN
    section_heading(
        eyebrow="COMPENSATION COMPARISON",
        title="Average vs Median Salary"
    )

    comparison_df = filtered_df.melt(
        id_vars="formatted_experience_level",
        value_vars=[
            "Average_Salary",
            "Median_Salary"
        ],
        var_name="Salary Metric",
        value_name="Salary"
    )

    fig = px.bar(
        comparison_df,
        x="formatted_experience_level",
        y="Salary",
        color="Salary Metric",
        barmode="group",
        title="Salary by Experience Level",
        color_discrete_sequence=[
            "#8B5CF6",
            "#2DD4BF"
        ]
    )

    fig.update_layout(
        xaxis_title="Experience Level",
        yaxis_title="Salary (Dataset Units)"
    )

    show_chart(fig, height=470)

    st.markdown("---")

    # MIN MAX RANGE
    section_heading(
        eyebrow="SALARY RANGE ANALYSIS",
        title="Minimum and Maximum Salary"
    )

    range_df = filtered_df.melt(
        id_vars="formatted_experience_level",
        value_vars=[
            "Minimum_Salary",
            "Maximum_Salary"
        ],
        var_name="Salary Range",
        value_name="Salary"
    )

    fig = px.bar(
        range_df,
        x="formatted_experience_level",
        y="Salary",
        color="Salary Range",
        barmode="group",
        title="Salary Range by Experience",
        color_discrete_sequence=[
            "#38BDF8",
            "#F59E0B"
        ]
    )

    show_chart(fig, height=450)

    st.markdown("---")

    # JOB DISTRIBUTION
    section_heading(
        eyebrow="EMPLOYMENT DISTRIBUTION",
        title="Job Records by Experience Level"
    )

    fig = px.pie(
        filtered_df,
        names="formatted_experience_level",
        values="Job_Count",
        hole=0.60,
        title="Experience-Level Job Distribution",
        color_discrete_sequence=[
            "#8B5CF6",
            "#38BDF8",
            "#2DD4BF",
            "#F59E0B",
            "#EC4899",
            "#6366F1"
        ]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    show_chart(fig, height=450)

    st.markdown("---")

    # TABLE
    section_heading(
        eyebrow="SALARY DATA EXPLORER",
        title="Detailed Salary Summary"
    )

    show_table(
        filtered_df.reset_index(drop=True),
        height=420
    )

    st.download_button(
        label="Download Salary Analysis CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="jobscope_salary_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "All salary figures are presented in Dataset Units. "
        "The source currency is not confirmed."
    )
