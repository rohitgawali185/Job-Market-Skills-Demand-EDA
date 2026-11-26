
import streamlit as st


PAGES = [
    "Home",
    "Dataset Overview",
    "Data Management",
    "Executive Dashboard",
    "Skills Demand",
    "Salary Analysis",
    "Industry Analysis",
    "Company Analysis",
    "Remote & Geographic",
    "Business Insights"
]


PAGE_ICONS = {
    "Home": "⌂",
    "Dataset Overview": "▦",
    "Data Management": "⇧",
    "Executive Dashboard": "◈",
    "Skills Demand": "✦",
    "Salary Analysis": "₹",
    "Industry Analysis": "▤",
    "Company Analysis": "◉",
    "Remote & Geographic": "◎",
    "Business Insights": "✧"
}


def render_sidebar():
    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 12px 4px 22px 4px;">
                <div style="
                    font-size: 27px;
                    font-weight: 800;
                    letter-spacing: -1px;
                    color: #F8FAFC;
                ">
                    JOB<span style="color:#8B5CF6;">SCOPE</span>
                </div>
                <div style="
                    font-size: 10px;
                    letter-spacing: 2px;
                    color: #94A3B8;
                    margin-top: 5px;
                ">
                    ANALYTICS PLATFORM
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="
                color: #94A3B8;
                font-size: 10px;
                font-weight: 700;
                letter-spacing: 1.5px;
                padding: 8px 4px;
            ">
                WORKSPACE
            </div>
            """,
            unsafe_allow_html=True
        )

        selected_page = st.radio(
            "Navigation",
            options=PAGES,
            format_func=lambda page: (
                f"{PAGE_ICONS[page]}   {page}"
            ),
            key="navigation_page",
            label_visibility="collapsed"
        )

        st.markdown("---")

        st.markdown(
            """
            <div style="
                background: rgba(139,92,246,0.10);
                border: 1px solid rgba(139,92,246,0.25);
                border-radius: 12px;
                padding: 14px;
            ">
                <div style="
                    color: #A78BFA;
                    font-size: 11px;
                    font-weight: 700;
                ">
                    PROJECT STATUS
                </div>
                <div style="
                    color: #F8FAFC;
                    font-size: 13px;
                    font-weight: 600;
                    margin-top: 7px;
                ">
                    Advanced EDA
                </div>
                <div style="
                    color: #94A3B8;
                    font-size: 11px;
                    margin-top: 4px;
                ">
                    Job Market & Skills Demand
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="
                color: #64748B;
                font-size: 10px;
                text-align: center;
                margin-top: 25px;
            ">
                JOBSCOPE ANALYTICS · 2026
            </div>
            """,
            unsafe_allow_html=True
        )

    return selected_page
