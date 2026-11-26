
import streamlit as st

from utils.helpers import hero_section, section_heading, format_number
from components.kpi_cards import render_kpi_cards


def get_kpi_data(data):
    kpi_df = data.get("final_job_market_kpi_summary")

    if kpi_df is None or kpi_df.empty:
        return {}

    if not {"KPI", "Value"}.issubset(kpi_df.columns):
        return {}

    return dict(zip(kpi_df["KPI"], kpi_df["Value"]))


def show(data):
    # HERO
    hero_section(
        eyebrow="JOB MARKET INTELLIGENCE PLATFORM",
        title="Understand the Job Market. Discover the Skills That Matter.",
        description=(
            "An advanced data analytics platform exploring job demand, "
            "salary patterns, industry trends, company hiring activity "
            "and emerging skill requirements."
        )
    )

    # KPI OVERVIEW
    section_heading(
        eyebrow="MARKET AT A GLANCE",
        title="Job Market Overview",
        description=(
            "A snapshot of the job market based on the analyzed dataset."
        )
    )

    kpi_data = get_kpi_data(data)

    if kpi_data:
        selected_kpis = {
            "Total Job Postings": kpi_data.get("Total Job Postings", 0),
            "Total Companies": kpi_data.get("Total Companies", 0),
            "Total Unique Skills": kpi_data.get("Total Unique Skills", 0),
            "Remote Job Postings": kpi_data.get("Remote Job Postings", 0)
        }

        render_kpi_cards(selected_kpis)
    else:
        st.info("KPI summary is not available. Check processed datasets.")

    st.markdown("---")

    # PROJECT MODULES
    section_heading(
        eyebrow="EXPLORE THE PLATFORM",
        title="Analytics Modules",
        description=(
            "Explore different dimensions of job market intelligence."
        )
    )

    modules = [
        (
            "01",
            "Dataset Overview",
            "Explore dataset files, structure, size and analytical coverage.",
            "▦"
        ),
        (
            "02",
            "Data Management",
            "Upload CSV files, inspect data quality and download cleaned data.",
            "⇧"
        ),
        (
            "03",
            "Executive Dashboard",
            "Monitor key market indicators and high-level performance.",
            "◈"
        ),
        (
            "04",
            "Skills Demand",
            "Identify in-demand skills and their relationship with salary.",
            "✦"
        ),
        (
            "05",
            "Salary Analysis",
            "Explore salary distributions and experience-level patterns.",
            "₹"
        ),
        (
            "06",
            "Industry Analysis",
            "Compare industry hiring demand and salary trends.",
            "▤"
        ),
        (
            "07",
            "Company Analysis",
            "Understand company hiring activity and organization patterns.",
            "◉"
        ),
        (
            "08",
            "Remote & Geographic",
            "Explore remote opportunities and geographic job distribution.",
            "◎"
        ),
        (
            "09",
            "Business Insights",
            "Discover analytical findings and data-driven recommendations.",
            "✧"
        )
    ]

    for start_index in range(0, len(modules), 3):
        current_modules = modules[start_index:start_index + 3]
        columns = st.columns(3)

        for column, module in zip(columns, current_modules):
            number, title, description, icon = module

            with column:
                st.markdown(
                    f"""
                    <div class="feature-card">
                        <div class="feature-icon">{icon}</div>
                        <div style="
                            color:#8B5CF6;
                            font-size:11px;
                            font-weight:700;
                            margin-bottom:8px;
                        ">
                            MODULE {number}
                        </div>
                        <div class="feature-title">{title}</div>
                        <div class="feature-description">
                            {description}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown("---")

    # PROJECT WORKFLOW
    section_heading(
        eyebrow="ANALYTICAL APPROACH",
        title="From Raw Data to Business Intelligence",
        description=(
            "A structured analytical workflow that transforms job "
            "posting data into meaningful insights."
        )
    )

    workflow = [
        ("01", "Data Collection", "Job posting and supporting datasets"),
        ("02", "Data Preparation", "Inspection, validation and quality checks"),
        ("03", "Exploratory Analysis", "Patterns, distributions and relationships"),
        ("04", "Advanced Analytics", "Statistical and comparative analysis"),
        ("05", "Business Intelligence", "Insights and actionable recommendations")
    ]

    for number, title, description in workflow:
        st.markdown(
            f"""
            <div style="
                display:flex;
                gap:18px;
                align-items:center;
                padding:14px 16px;
                margin-bottom:9px;
                background:#151F35;
                border:1px solid rgba(148,163,184,0.12);
                border-radius:12px;
            ">
                <div style="
                    color:#8B5CF6;
                    font-size:18px;
                    font-weight:800;
                    min-width:35px;
                ">{number}</div>
                <div>
                    <div style="
                        color:#F8FAFC;
                        font-size:14px;
                        font-weight:700;
                    ">{title}</div>
                    <div style="
                        color:#94A3B8;
                        font-size:12px;
                        margin-top:4px;
                    ">{description}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # FOOTER
    st.markdown(
        """
        <div style="
            text-align:center;
            padding:28px 10px 12px 10px;
            color:#64748B;
            font-size:11px;
        ">
            JOBSCOPE ANALYTICS · ADVANCED EDA PROJECT
            <br>
            Turning Job Market Data into Meaningful Intelligence
        </div>
        """,
        unsafe_allow_html=True
    )
