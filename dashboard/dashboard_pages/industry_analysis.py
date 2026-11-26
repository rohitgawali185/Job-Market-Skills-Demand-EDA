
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
        eyebrow="INDUSTRY INTELLIGENCE",
        title="Industry Analysis",
        description=(
            "Explore industry-wise job demand, salary benchmarks "
            "and hiring patterns to understand market opportunities."
        )
    )

    # LOAD DATA
    demand_df = data.get("industry_job_demand")
    salary_df = data.get("industry_wise_salary_analysis")

    if demand_df is None or demand_df.empty:
        st.warning("Industry job demand dataset is unavailable.")
        return

    if not {
        "industry_name",
        "Total_Job_Postings"
    }.issubset(demand_df.columns):
        st.error("Expected columns are missing from industry demand data.")
        return

    demand_df = demand_df.copy()
    demand_df["Total_Job_Postings"] = pd.to_numeric(
        demand_df["Total_Job_Postings"],
        errors="coerce"
    )

    demand_df = demand_df.dropna(
        subset=["industry_name", "Total_Job_Postings"]
    )

    if demand_df.empty:
        st.warning("No valid industry demand records found.")
        return

    # FILTER
    section_heading(
        eyebrow="ANALYSIS CONTROLS",
        title="Industry Selection"
    )

    top_n = st.slider(
        "Number of industries to display",
        min_value=5,
        max_value=min(30, len(demand_df)),
        value=min(15, len(demand_df))
    )

    selected_df = demand_df.nlargest(
        top_n,
        "Total_Job_Postings"
    )

    st.markdown("---")

    # KPI
    section_heading(
        eyebrow="INDUSTRY MARKET INDICATORS",
        title="Industry Demand Overview"
    )

    total_industries = demand_df["industry_name"].nunique()
    total_jobs = demand_df["Total_Job_Postings"].sum()

    leading_industry = demand_df.loc[
        demand_df["Total_Job_Postings"].idxmax(),
        "industry_name"
    ]

    leading_jobs = demand_df["Total_Job_Postings"].max()

    columns = st.columns(4)

    metrics = [
        (
            "Industries Analyzed",
            format_number(total_industries),
            "Distinct industry categories",
            "▤"
        ),
        (
            "Total Job Records",
            format_number(total_jobs),
            "Sum of industry job counts",
            "▦"
        ),
        (
            "Leading Industry",
            str(leading_industry),
            "Highest reported demand",
            "✦"
        ),
        (
            "Leading Demand",
            format_number(leading_jobs),
            "Job records",
            "◈"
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

    # DEMAND CHART
    section_heading(
        eyebrow="HIRING DEMAND RANKING",
        title=f"Top {top_n} Industries by Job Postings"
    )

    fig = px.bar(
        selected_df.sort_values("Total_Job_Postings"),
        x="Total_Job_Postings",
        y="industry_name",
        orientation="h",
        color="Total_Job_Postings",
        color_continuous_scale=["#38BDF8", "#8B5CF6"],
        title="Industry-wise Job Demand"
    )

    show_chart(fig, height=600)

    st.markdown("---")

    # SALARY ANALYSIS
    section_heading(
        eyebrow="INDUSTRY COMPENSATION",
        title="Industry-wise Salary Analysis"
    )

    if salary_df is not None and not salary_df.empty:

        required_salary_columns = {
            "industry_name",
            "Job_Count",
            "Average_Salary",
            "Median_Salary"
        }

        if required_salary_columns.issubset(salary_df.columns):

            salary_chart_df = salary_df.copy()

            for column in [
                "Job_Count",
                "Average_Salary",
                "Median_Salary"
            ]:
                salary_chart_df[column] = pd.to_numeric(
                    salary_chart_df[column],
                    errors="coerce"
                )

            salary_chart_df = salary_chart_df.dropna(
                subset=["Average_Salary", "Median_Salary"]
            )

            if not salary_chart_df.empty:

                salary_chart_df = salary_chart_df.nlargest(
                    top_n,
                    "Job_Count"
                )

                salary_long = salary_chart_df.melt(
                    id_vars="industry_name",
                    value_vars=[
                        "Average_Salary",
                        "Median_Salary"
                    ],
                    var_name="Salary Metric",
                    value_name="Salary"
                )

                fig = px.bar(
                    salary_long,
                    x="industry_name",
                    y="Salary",
                    color="Salary Metric",
                    barmode="group",
                    title="Average vs Median Salary by Industry",
                    color_discrete_sequence=[
                        "#8B5CF6",
                        "#2DD4BF"
                    ]
                )

                fig.update_layout(
                    xaxis_title="Industry",
                    yaxis_title="Salary (Dataset Units)"
                )

                show_chart(fig, height=520)

                section_heading(
                    eyebrow="SALARY DATA EXPLORER",
                    title="Industry Salary Details"
                )

                show_table(
                    salary_chart_df.reset_index(drop=True),
                    height=400
                )

            else:
                st.info("No valid salary records available.")

        else:
            st.info(
                "Expected salary columns are unavailable "
                "in the industry salary dataset."
            )

    else:
        st.info("Industry salary dataset is unavailable.")

    st.markdown("---")

    # DATA TABLE
    section_heading(
        eyebrow="INDUSTRY DATA EXPLORER",
        title="Industry Demand Details"
    )

    show_table(
        selected_df.reset_index(drop=True),
        height=450
    )

    st.download_button(
        label="Download Industry Analysis CSV",
        data=selected_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="jobscope_industry_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "Industry job counts and salary values reflect the "
        "processed datasets. Salary is shown in Dataset Units."
    )
