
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
        eyebrow="WORKFORCE SKILL INTELLIGENCE",
        title="Skills Demand Analysis",
        description=(
            "Discover the most in-demand skills, understand "
            "their hiring demand and explore salary patterns across "
            "different skill categories."
        )
    )

    # LOAD DATA
    skills_df = data.get("in_demand_skills_salary_analysis")

    if skills_df is None or skills_df.empty:
        st.warning("Skills analysis dataset is unavailable.")
        return

    required_columns = {
        "skill_name",
        "Job_Count",
        "Average_Salary",
        "Median_Salary"
    }

    if not required_columns.issubset(skills_df.columns):
        st.error("The skills dataset does not contain the expected columns.")
        st.write("Available columns:", skills_df.columns.tolist())
        return

    chart_df = skills_df.copy()

    for column in [
        "Job_Count",
        "Average_Salary",
        "Median_Salary"
    ]:
        chart_df[column] = pd.to_numeric(
            chart_df[column],
            errors="coerce"
        )

    chart_df = chart_df.dropna(
        subset=["skill_name", "Job_Count"]
    )

    if chart_df.empty:
        st.warning("No valid skill records available.")
        return

    chart_df = chart_df.sort_values(
        "Job_Count",
        ascending=False
    )

    # FILTERS
    section_heading(
        eyebrow="ANALYSIS CONTROLS",
        title="Customize Skill Analysis"
    )

    maximum_skills = min(20, len(chart_df))

    selected_top_n = st.slider(
        "Number of skills to display",
        min_value=5,
        max_value=maximum_skills,
        value=maximum_skills
    )

    selected_df = chart_df.head(selected_top_n)

    st.markdown("---")

    # KPIs
    section_heading(
        eyebrow="SKILL MARKET INDICATORS",
        title="Demand Overview"
    )

    total_skills = chart_df["skill_name"].nunique()
    total_skill_records = chart_df["Job_Count"].sum()

    top_skill = chart_df.iloc[0]["skill_name"]
    top_skill_count = chart_df.iloc[0]["Job_Count"]

    average_demand = chart_df["Job_Count"].mean()

    columns = st.columns(4)

    metrics = [
        (
            "Skills Analyzed",
            format_number(total_skills),
            "Distinct skill records",
            "✦"
        ),
        (
            "Skill Job Records",
            format_number(total_skill_records),
            "Sum of reported job counts",
            "▦"
        ),
        (
            "Leading Skill",
            str(top_skill),
            f"{format_number(top_skill_count)} job records",
            "◈"
        ),
        (
            "Average Demand",
            format_number(average_demand, 1),
            "Records per skill",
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

    # TOP SKILLS
    section_heading(
        eyebrow="HIRING DEMAND RANKING",
        title=f"Top {selected_top_n} In-Demand Skills"
    )

    fig = px.bar(
        selected_df.sort_values("Job_Count"),
        x="Job_Count",
        y="skill_name",
        orientation="h",
        color="Job_Count",
        color_continuous_scale=["#38BDF8", "#8B5CF6"],
        title="Skill-wise Job Demand"
    )

    fig.update_layout(
        xaxis_title="Job Count",
        yaxis_title="Skill"
    )

    show_chart(fig, height=550)

    st.markdown("---")

    # SALARY ANALYSIS
    section_heading(
        eyebrow="SKILL VALUE ANALYSIS",
        title="Salary Comparison by Skill",
        description=(
            "Compare average and median salary values for the "
            "selected high-demand skills."
        )
    )

    salary_df = selected_df.dropna(
        subset=["Average_Salary", "Median_Salary"]
    )

    if not salary_df.empty:

        salary_long = salary_df.melt(
            id_vars="skill_name",
            value_vars=[
                "Average_Salary",
                "Median_Salary"
            ],
            var_name="Salary Metric",
            value_name="Salary"
        )

        fig = px.bar(
            salary_long,
            x="skill_name",
            y="Salary",
            color="Salary Metric",
            barmode="group",
            title="Average vs Median Salary by Skill",
            color_discrete_sequence=[
                "#8B5CF6",
                "#2DD4BF"
            ]
        )

        fig.update_layout(
            xaxis_title="Skill",
            yaxis_title="Salary (Dataset Units)"
        )

        show_chart(fig, height=480)

    else:
        st.info("Salary information is unavailable for these skills.")

    st.markdown("---")

    # SCATTER ANALYSIS
    section_heading(
        eyebrow="DEMAND VS COMPENSATION",
        title="Skill Demand and Average Salary Relationship"
    )

    scatter_df = chart_df.dropna(
        subset=["Job_Count", "Average_Salary"]
    )

    if not scatter_df.empty:

        fig = px.scatter(
            scatter_df,
            x="Job_Count",
            y="Average_Salary",
            size="Job_Count",
            color="skill_name",
            hover_name="skill_name",
            title="Job Demand vs Average Salary",
            labels={
                "Job_Count": "Job Count",
                "Average_Salary": "Average Salary (Dataset Units)"
            }
        )

        show_chart(fig, height=500)

    else:
        st.info("Not enough data for the demand-salary comparison.")

    st.markdown("---")

    # DATA TABLE
    section_heading(
        eyebrow="SKILL DATA EXPLORER",
        title="Detailed Skills Analysis"
    )

    show_table(
        selected_df.reset_index(drop=True),
        height=450
    )

    st.download_button(
        label="Download Skills Analysis CSV",
        data=selected_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="jobscope_skills_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "Salary values are shown in Dataset Units. "
        "Job counts represent the values provided by the processed dataset."
    )
