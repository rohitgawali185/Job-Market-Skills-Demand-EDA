
import streamlit as st
from utils.helpers import section_heading


def render_header(page_title, page_description, eyebrow="JOBSCOPE ANALYTICS"):
    section_heading(
        eyebrow=eyebrow,
        title=page_title,
        description=page_description
    )

    st.markdown(
        """
        <div style="
            height: 1px;
            background: linear-gradient(
                90deg,
                rgba(139,92,246,0.65),
                rgba(56,189,248,0.25),
                transparent
            );
            margin: 18px 0 28px 0;
        "></div>
        """,
        unsafe_allow_html=True
    )
