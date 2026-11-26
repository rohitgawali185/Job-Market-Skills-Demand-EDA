
from pathlib import Path
import sys
import importlib
import streamlit as st


# ==================================================
# PROJECT PATH CONFIGURATION
# ==================================================

DASHBOARD_DIR = Path(__file__).resolve().parent
PROJECT_DIR = DASHBOARD_DIR.parent

if str(DASHBOARD_DIR) not in sys.path:
    sys.path.insert(0, str(DASHBOARD_DIR))

if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="JobScope Analytics | Job Market Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CUSTOM CSS
# ==================================================

CSS_PATH = DASHBOARD_DIR / "assets" / "style.css"

if CSS_PATH.exists():

    with open(CSS_PATH, "r", encoding="utf-8") as css_file:
        css_content = css_file.read()

    st.markdown(
        f"<style>{css_content}</style>",
        unsafe_allow_html=True
    )

else:
    st.warning("Custom stylesheet was not found.")


# Hide Streamlit's default multipage navigation
st.markdown(
    """
    <style>
    [data-testid="stSidebarNav"] {
        display: none !important;
    }

    [data-testid="stSidebarNavSeparator"] {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# IMPORT PROJECT MODULES
# ==================================================

from utils.data_loader import load_processed_data
from components.sidebar import render_sidebar


# Dashboard page modules
home = importlib.import_module("dashboard_pages.home")
dataset_overview = importlib.import_module("dashboard_pages.dataset_overview")
data_management = importlib.import_module("dashboard_pages.data_management")
executive_dashboard = importlib.import_module("dashboard_pages.executive_dashboard")
skills_demand = importlib.import_module("dashboard_pages.skills_demand")
salary_analysis = importlib.import_module("dashboard_pages.salary_analysis")
industry_analysis = importlib.import_module("dashboard_pages.industry_analysis")
company_analysis = importlib.import_module("dashboard_pages.company_analysis")
remote_geographic = importlib.import_module("dashboard_pages.remote_geographic")
business_insights = importlib.import_module("dashboard_pages.business_insights")


# ==================================================
# APPLICATION HEADER
# ==================================================

st.markdown(
    """
<div style="display:flex; justify-content:space-between; align-items:center;
padding:8px 0 18px 0; border-bottom:1px solid rgba(148,163,184,0.15);
margin-bottom:22px;">
    <div>
        <div style="font-size:12px; letter-spacing:2px;
        color:#38BDF8; font-weight:700;">
            JOB MARKET INTELLIGENCE PLATFORM
        </div>
        <div style="font-size:13px; color:#94A3B8; margin-top:5px;">
            Advanced Data Analytics • Interactive Reporting
        </div>
    </div>
    <div style="color:#2DD4BF; font-size:12px; font-weight:600;">
        ● ANALYTICS WORKSPACE
    </div>
</div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# LOAD PROCESSED DATA
# ==================================================

@st.cache_data(show_spinner="Loading JobScope datasets...")
def get_project_data():
    return load_processed_data()


try:

    project_data = get_project_data()

except Exception as error:

    st.error("Unable to load project datasets.")

    with st.expander("View technical error details"):
        st.exception(error)

    st.stop()


if not project_data:

    st.error(
        "No processed datasets were found. "
        "Please check the project's data/processed folder."
    )

    st.stop()


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

selected_page = render_sidebar()


# ==================================================
# PAGE ROUTING
# ==================================================

page_mapping = {

    "Home": home.show,

    "Dataset Overview": dataset_overview.show,

    "Data Management": data_management.show,

    "Executive Dashboard": executive_dashboard.show,

    "Skills Demand": skills_demand.show,

    "Salary Analysis": salary_analysis.show,

    "Industry Analysis": industry_analysis.show,

    "Company Analysis": company_analysis.show,

    "Remote & Geographic": remote_geographic.show,

    "Business Insights": business_insights.show

}


# ==================================================
# RENDER SELECTED PAGE
# ==================================================

page_function = page_mapping.get(selected_page)

if page_function is not None:

    try:

        page_function(project_data)

    except Exception as error:

        st.error(
            f"An error occurred while loading "
            f"{selected_page}."
        )

        with st.expander("View technical error details"):

            st.exception(error)

else:

    st.warning("Please select a valid dashboard page.")


# ==================================================
# GLOBAL FOOTER
# ==================================================

st.markdown(
    """
<div style="text-align:center; padding:25px 0 12px 0;
margin-top:35px; border-top:1px solid rgba(148,163,184,0.15);
color:#94A3B8; font-size:12px;">
    <strong style="color:#F8FAFC;">
        JOBSCOPE ANALYTICS
    </strong>
    <br>
    Job Market & Skills Demand Intelligence
    <br>
    Built with Python • Streamlit • Pandas • Plotly
</div>
    """,
    unsafe_allow_html=True
)
