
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
        eyebrow="CORPORATE HIRING INTELLIGENCE",
        title="Company Analysis",
        description=(
            "Explore company hiring activity, recruitment leaders "
            "and workforce demand across organization sizes."
        )
    )

    # LOAD DATASETS
    company_df = data.get("company_job_summary")
    size_df = data.get("company_size_analysis")
    size_demand_df = data.get("company_size_job_demand_analysis")

    if company_df is None or company_df.empty:
        st.warning("Company job summary dataset is unavailable.")
        return

    st.markdown("---")

    # COMPANY SUMMARY
    section_heading(
        eyebrow="CORPORATE MARKET INDICATORS",
        title="Company Hiring Overview"
    )

    numeric_columns = company_df.select_dtypes(
        include="number"
    ).columns.tolist()

    company_name_column = next(
        (
            column for column in company_df.columns
            if "company" in column.lower()
            and "name" in column.lower()
        ),
        None
    )

    job_count_column = next(
        (
            column for column in numeric_columns
            if "job" in column.lower()
            or "posting" in column.lower()
        ),
        numeric_columns[0] if numeric_columns else None
    )

    total_companies = (
        company_df[company_name_column].nunique()
        if company_name_column else len(company_df)
    )

    total_jobs = (
        company_df[job_count_column].sum()
        if job_count_column else 0
    )

    top_company = "N/A"
    top_company_jobs = 0

    if company_name_column and job_count_column:
        ranking_df = company_df.dropna(
            subset=[company_name_column, job_count_column]
        )

        if not ranking_df.empty:
            top_row = ranking_df.loc[
                ranking_df[job_count_column].idxmax()
            ]

            top_company = str(top_row[company_name_column])
            top_company_jobs = top_row[job_count_column]

    columns = st.columns(3)

    metrics = [
        (
            "Companies Analyzed",
            format_number(total_companies),
            "Distinct organizations",
            "◉"
        ),
        (
            "Total Job Records",
            format_number(total_jobs),
            "Sum of company job counts",
            "▦"
        ),
        (
            "Top Company Hiring",
            format_number(top_company_jobs),
            top_company[:45],
            "✦"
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

    # TOP COMPANIES
    section_heading(
        eyebrow="RECRUITMENT LEADERS",
        title="Top 15 Companies by Job Postings"
    )

    if company_name_column and job_count_column:

        top_companies = company_df.nlargest(
            15,
            job_count_column
        )

        fig = px.bar(
            top_companies.sort_values(job_count_column),
            x=job_count_column,
            y=company_name_column,
            orientation="h",
            title="Company-wise Hiring Demand",
            color_discrete_sequence=["#8B5CF6"]
        )

        show_chart(fig, height=650)

        section_heading(
            eyebrow="COMPANY RANKING",
            title="Top Hiring Organizations"
        )

        show_table(
            top_companies.reset_index(drop=True),
            height=450
        )

    else:
        st.info("Company name or job count column not identified.")

    st.markdown("---")

    # COMPANY SIZE
    section_heading(
        eyebrow="ORGANIZATION SIZE ANALYSIS",
        title="Company Size Distribution"
    )

    if size_df is not None and not size_df.empty:

        categorical_columns = size_df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

        numeric_columns = size_df.select_dtypes(
            include="number"
        ).columns.tolist()

        if categorical_columns and numeric_columns:

            category_column = categorical_columns[0]
            value_column = next(
                (
                    column for column in numeric_columns
                    if "company" in column.lower()
                    or "count" in column.lower()
                ),
                numeric_columns[0]
            )

            fig = px.bar(
                size_df,
                x=category_column,
                y=value_column,
                title="Company Distribution by Size",
                color_discrete_sequence=["#38BDF8"]
            )

            show_chart(fig, height=420)

            show_table(size_df, height=350)

        else:
            show_table(size_df)

    else:
        st.info("Company size dataset is unavailable.")

    st.markdown("---")

    # COMPANY SIZE JOB DEMAND
    section_heading(
        eyebrow="HIRING CAPACITY",
        title="Job Demand by Company Size"
    )

    if size_demand_df is not None and not size_demand_df.empty:

        category_columns = size_demand_df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

        numeric_columns = size_demand_df.select_dtypes(
            include="number"
        ).columns.tolist()

        if category_columns and numeric_columns:

            category_column = category_columns[0]

            value_column = next(
                (
                    column for column in numeric_columns
                    if "job" in column.lower()
                    or "posting" in column.lower()
                ),
                numeric_columns[0]
            )

            fig = px.bar(
                size_demand_df,
                x=category_column,
                y=value_column,
                title="Job Postings by Company Size",
                color_discrete_sequence=["#2DD4BF"]
            )

            show_chart(fig, height=430)

            show_table(size_demand_df, height=350)

        else:
            show_table(size_demand_df)

    else:
        st.info("Company size job demand dataset is unavailable.")

    st.markdown("---")

    # EXPORT
    section_heading(
        eyebrow="DATA EXPORT",
        title="Download Company Analysis"
    )

    st.download_button(
        label="Download Company Analysis CSV",
        data=company_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="jobscope_company_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "Company hiring metrics reflect the processed company "
        "analysis datasets."
    )
