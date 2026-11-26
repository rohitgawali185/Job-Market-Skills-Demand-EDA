
import html
import pandas as pd
import streamlit as st
import plotly.express as px


# --------------------------------------------------
# COLUMN DETECTION
# --------------------------------------------------

def normalize_column_name(column):
    return str(column).strip().lower().replace("_", " ").replace("-", " ")


def find_column(df, candidates):
    if df is None or df.empty:
        return None

    normalized_columns = {
        normalize_column_name(column): column
        for column in df.columns
    }

    for candidate in candidates:
        normalized_candidate = normalize_column_name(candidate)

        if normalized_candidate in normalized_columns:
            return normalized_columns[normalized_candidate]

    for candidate in candidates:
        normalized_candidate = normalize_column_name(candidate)

        for normalized, original in normalized_columns.items():
            if normalized_candidate in normalized:
                return original

    return None


# --------------------------------------------------
# DATA FORMATTING
# --------------------------------------------------

def format_number(value, decimals=0):
    try:
        if pd.isna(value):
            return "N/A"

        value = float(value)

        if abs(value) >= 1_000_000:
            return f"{value / 1_000_000:.{decimals}f}M"

        if abs(value) >= 1_000:
            return f"{value / 1_000:.{decimals}f}K"

        return f"{value:,.{decimals}f}"

    except (ValueError, TypeError):
        return str(value)


def safe_numeric(series):
    return pd.to_numeric(series, errors="coerce")


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

def hero_section(eyebrow, title, description):
    safe_eyebrow = html.escape(str(eyebrow))
    safe_title = html.escape(str(title))
    safe_description = html.escape(str(description))

    st.markdown(
        f"""
        <div class="hero-section">
            <div class="hero-eyebrow">{safe_eyebrow}</div>
            <div class="hero-title">{safe_title}</div>
            <div class="hero-description">{safe_description}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# SECTION HEADING
# --------------------------------------------------

def section_heading(eyebrow, title, description=None):
    safe_eyebrow = html.escape(str(eyebrow))
    safe_title = html.escape(str(title))

    description_html = ""

    if description:
        safe_description = html.escape(str(description))
        description_html = (
            f'<p class="section-description">{safe_description}</p>'
        )

    st.markdown(
        f"""
        <div class="section-heading-wrapper">
            <div class="section-eyebrow">{safe_eyebrow}</div>
            <div class="section-heading">{safe_title}</div>
            {description_html}
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# KPI CARD
# --------------------------------------------------

def metric_card(label, value, note="", icon=""):
    safe_label = html.escape(str(label))
    safe_value = html.escape(str(value))
    safe_note = html.escape(str(note))
    safe_icon = html.escape(str(icon))

    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">
                <span>{safe_icon}</span>
                {safe_label}
            </div>
            <div class="kpi-value">{safe_value}</div>
            <div class="kpi-note">{safe_note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# TABLE DISPLAY
# --------------------------------------------------

def show_table(df, height=400):
    if df is None or df.empty:
        st.info("No data available to display.")
        return

    st.dataframe(
        df,
        use_container_width=True,
        height=height,
        hide_index=True
    )


# --------------------------------------------------
# PLOTLY CHART THEME
# --------------------------------------------------

def chart_theme(fig, height=420):
    fig.update_layout(
        height=height,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            color="#F8FAFC",
            size=12
        ),
        title=dict(
            font=dict(size=17, color="#F8FAFC"),
            x=0.02
        ),
        margin=dict(l=20, r=20, t=65, b=30),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1")
        ),
        xaxis=dict(
            gridcolor="rgba(148,163,184,0.12)",
            zerolinecolor="rgba(148,163,184,0.15)"
        ),
        yaxis=dict(
            gridcolor="rgba(148,163,184,0.12)",
            zerolinecolor="rgba(148,163,184,0.15)"
        )
    )

    return fig


def show_chart(fig, height=420):
    if fig is None:
        st.info("Chart is not available.")
        return

    fig = chart_theme(fig, height)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )


# --------------------------------------------------
# BAR CHART
# --------------------------------------------------

def make_bar_chart(
    df,
    x_candidates,
    y_candidates,
    title,
    top_n=10,
    orientation="v"
):
    if df is None or df.empty:
        return None

    x_column = find_column(df, x_candidates)
    y_column = find_column(df, y_candidates)

    if not x_column or not y_column:
        return None

    chart_df = df[[x_column, y_column]].copy()
    chart_df[y_column] = safe_numeric(chart_df[y_column])

    chart_df = chart_df.dropna()

    if chart_df.empty:
        return None

    chart_df = chart_df.sort_values(
        by=y_column,
        ascending=False
    ).head(top_n)

    if orientation == "h":
        fig = px.bar(
            chart_df,
            x=y_column,
            y=x_column,
            orientation="h",
            title=title,
            color=y_column,
            color_continuous_scale=["#38BDF8", "#8B5CF6"]
        )
        fig.update_yaxes(categoryorder="total ascending")
    else:
        fig = px.bar(
            chart_df,
            x=x_column,
            y=y_column,
            title=title,
            color=y_column,
            color_continuous_scale=["#38BDF8", "#8B5CF6"]
        )

    return chart_theme(fig)


# --------------------------------------------------
# EMPTY STATE
# --------------------------------------------------

def show_empty(message="No data available for this section."):
    st.markdown(
        f"""
        <div class="status-panel">
            <p>{html.escape(str(message))}</p>
        </div>
        """,
        unsafe_allow_html=True
    )
