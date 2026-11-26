
import streamlit as st
import pandas as pd
import html

from utils.helpers import (
    hero_section,
    section_heading,
    metric_card,
    show_table,
    format_number
)


def show(data):

    hero_section(
        eyebrow="STRATEGIC DECISION INTELLIGENCE",
        title="Business Insights",
        description=(
            "Transform job market analytics into meaningful findings, "
            "actionable recommendations and data-driven decisions."
        )
    )

    # LOAD DATASETS
    insights_df = data.get("final_business_insights")
    recommendations_df = data.get("final_business_recommendations")
    audit_df = data.get("final_project_output_audit")
    statistics_df = data.get("final_project_statistical_overview")

    st.markdown("---")

    # KEY INSIGHTS
    section_heading(
        eyebrow="EXECUTIVE FINDINGS",
        title="Key Business Insights"
    )

    if insights_df is not None and not insights_df.empty:

        if {"Area", "Finding"}.issubset(insights_df.columns):

            for _, row in insights_df.iterrows():

                area = html.escape(str(row["Area"]))
                finding = html.escape(str(row["Finding"]))

                st.markdown(
                    f"""
                    <div class="feature-card">
                        <div class="feature-icon">✦</div>
                        <div class="feature-title">{area}</div>
                        <div class="feature-description">{finding}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            show_table(insights_df)

    else:
        st.info("Business insights dataset is unavailable.")

    st.markdown("---")

    # RECOMMENDATIONS
    section_heading(
        eyebrow="STRATEGIC ACTION PLAN",
        title="Business Recommendations"
    )

    if recommendations_df is not None and not recommendations_df.empty:

        if {"Area", "Recommendation"}.issubset(
            recommendations_df.columns
        ):

            for index, row in recommendations_df.iterrows():

                area = html.escape(str(row["Area"]))
                recommendation = html.escape(
                    str(row["Recommendation"])
                )

                st.markdown(
                    f"""
                    <div class="feature-card">
                        <div class="feature-icon">0{index + 1}</div>
                        <div class="feature-title">{area}</div>
                        <div class="feature-description">
                            {recommendation}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            show_table(recommendations_df)

    else:
        st.info("Business recommendations dataset is unavailable.")

    st.markdown("---")

    # STATISTICAL OVERVIEW
    section_heading(
        eyebrow="QUANTITATIVE VALIDATION",
        title="Statistical Overview"
    )

    if statistics_df is not None and not statistics_df.empty:

        show_table(
            statistics_df,
            height=450
        )

        st.download_button(
            label="Download Statistical Overview",
            data=statistics_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="jobscope_statistical_overview.csv",
            mime="text/csv"
        )

    else:
        st.info("Statistical overview dataset is unavailable.")

    st.markdown("---")

    # OUTPUT AUDIT
    section_heading(
        eyebrow="PROJECT QUALITY CONTROL",
        title="Processed Output Audit"
    )

    if audit_df is not None and not audit_df.empty:

        st.caption(
            "Review the generated analytical outputs and their "
            "available validation information."
        )

        show_table(
            audit_df,
            height=450
        )

        st.download_button(
            label="Download Output Audit",
            data=audit_df.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="jobscope_output_audit.csv",
            mime="text/csv"
        )

    else:
        st.info("Project output audit dataset is unavailable.")

    st.markdown("---")

    # FINAL PROJECT SUMMARY
    section_heading(
        eyebrow="PROJECT DELIVERABLE",
        title="JobScope Analytics Summary"
    )

    summary_columns = st.columns(3)

    summary_metrics = [
        (
            "Analytical Focus",
            "Job Market",
            "Demand, skills and hiring trends"
        ),
        (
            "Decision Support",
            "Data-Driven",
            "Findings and recommendations"
        ),
        (
            "Project Output",
            "Analytics",
            "Processed datasets and reports"
        )
    ]

    for column, metric in zip(
        summary_columns,
        summary_metrics
    ):
        with column:
            metric_card(
                label=metric[0],
                value=metric[1],
                note=metric[2],
                icon="✧"
            )

    st.caption(
        "Insights and recommendations are based on the processed "
        "project datasets. Interpret findings within the scope and "
        "limitations of the available data."
    )
