
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.helpers import (
    hero_section,
    section_heading,
    show_chart,
    show_table,
    format_number
)

from components.kpi_cards import render_kpi_cards


def get_kpis(data):
    df = data.get("final_job_market_kpi_summary")

    if df is None or df.empty:
        return {}

    if not {"KPI", "Value"}.issubset(df.columns):
        return {}

    return dict(zip(df["KPI"], df["Value"]))


def show(data):

    hero_section(
        eyebrow="EXECUTIVE INTELLIGENCE",
        title="Job Market Executive Dashboard",
        description=(
            "A consolidated view of hiring demand, workforce skills, "
            "salary patterns and industry opportunities."
        )
    )

    # KPI SECTION
    section_heading(
        eyebrow="KEY PERFORMANCE INDICATORS",
        title="Market Performance Snapshot",
        description="Core metrics from the analyzed job posting dataset."
    )

    kpis = get_kpis(data)

    if kpis:
        render_kpi_cards(kpis)
    else:
        st.warning("KPI summary dataset is unavailable.")

    st.markdown("---")

    # SKILLS AND INDUSTRY
    section_heading(
        eyebrow="MARKET DEMAND",
        title="Skills & Industry Intelligence"
    )

    skills_df = data.get("in_demand_skills_salary_analysis")
    industry_df = data.get("industry_job_demand")

    left, right = st.columns(2)

    with left:
        if skills_df is not None and not skills_df.empty:
            skill_column = "skill_name"
            count_column = "Job_Count"

            if {skill_column, count_column}.issubset(skills_df.columns):
                chart_df = skills_df.nlargest(10, count_column)

                fig = px.bar(
                    chart_df.sort_values(count_column),
                    x=count_column,
                    y=skill_column,
                    orientation="h",
                    title="Top 10 In-Demand Skills",
                    color_discrete_sequence=["#8B5CF6"]
                )

                show_chart(fig, height=430)
            else:
                st.info("Required skill columns are unavailable.")
        else:
            st.info("Skills analysis is unavailable.")

    with right:
        if industry_df is not None and not industry_df.empty:
            if {
                "industry_name",
                "Total_Job_Postings"
            }.issubset(industry_df.columns):

                chart_df = industry_df.nlargest(
                    10,
                    "Total_Job_Postings"
                )

                fig = px.bar(
                    chart_df.sort_values("Total_Job_Postings"),
                    x="Total_Job_Postings",
                    y="industry_name",
                    orientation="h",
                    title="Top 10 Industries by Job Demand",
                    color_discrete_sequence=["#38BDF8"]
                )

                show_chart(fig, height=430)
            else:
                st.info("Required industry columns are unavailable.")
        else:
            st.info("Industry analysis is unavailable.")

    st.markdown("---")

    # SALARY ANALYSIS
    section_heading(
        eyebrow="COMPENSATION INTELLIGENCE",
        title="Salary by Experience Level",
        description=(
            "Compare average and median salary across experience levels."
        )
    )

    salary_df = data.get("experience_salary_summary")

    if salary_df is not None and not salary_df.empty:

        required = {
            "formatted_experience_level",
            "Average_Salary",
            "Median_Salary"
        }

        if required.issubset(salary_df.columns):

            salary_chart = salary_df.melt(
                id_vars="formatted_experience_level",
                value_vars=["Average_Salary", "Median_Salary"],
                var_name="Salary Metric",
                value_name="Salary"
            )

            fig = px.bar(
                salary_chart,
                x="formatted_experience_level",
                y="Salary",
                color="Salary Metric",
                barmode="group",
                title="Average vs Median Salary",
                color_discrete_sequence=[
                    "#8B5CF6",
                    "#2DD4BF"
                ]
            )

            fig.update_layout(
                xaxis_title="Experience Level",
                yaxis_title="Salary (Dataset Units)"
            )

            show_chart(fig, height=430)

        else:
            st.info("Required salary columns are unavailable.")

    else:
        st.info("Experience salary analysis is unavailable.")

    st.markdown("---")

    # BUSINESS INSIGHTS
    section_heading(
        eyebrow="BUSINESS INTELLIGENCE",
        title="Key Market Findings",
        description="Highlights generated from the project's analysis."
    )

    insights_df = data.get("final_business_insights")

    if insights_df is not None and not insights_df.empty:

        if {"Area", "Finding"}.issubset(insights_df.columns):

            for _, row in insights_df.iterrows():

                st.markdown(
                    f"""
                    <div class="feature-card" style="margin-bottom:12px;">
                        <div class="feature-icon">✦</div>
                        <div class="feature-title">
                            {row["Area"]}
                        </div>
                        <div class="feature-description">
                            {row["Finding"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            show_table(insights_df)

    else:
        st.info("Business insights dataset is unavailable.")

    st.markdown("---")

    # FOOTNOTE
    st.caption(
        "Salary values are displayed in Dataset Units because "
        "the source currency is not confirmed."
    )
