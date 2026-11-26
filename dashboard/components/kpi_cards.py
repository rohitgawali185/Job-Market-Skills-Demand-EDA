
import streamlit as st
from utils.helpers import metric_card, format_number


def render_kpi_cards(kpi_data):
    """
    Display KPI metrics in responsive columns.

    Expected input:
    {
        "Total Job Postings": 123849,
        "Total Companies": 24474,
        "Unique Job Titles": 72521,
        "Remote Job Postings": 15246
    }
    """

    if not kpi_data:
        st.info("KPI information is not available.")
        return

    icons = {
        "Total Job Postings": "▦",
        "Total Companies": "◉",
        "Unique Job Titles": "✦",
        "Unique Job Locations": "◎",
        "Total Unique Skills": "◇",
        "Remote Job Postings": "⌂",
        "Average Salary": "₹",
        "Median Salary": "◈"
    }

    notes = {
        "Total Job Postings": "Total opportunities analyzed",
        "Total Companies": "Organizations in the dataset",
        "Unique Job Titles": "Distinct job roles",
        "Unique Job Locations": "Locations represented",
        "Total Unique Skills": "Distinct skills identified",
        "Remote Job Postings": "Remote opportunities",
        "Average Salary": "Dataset Units",
        "Median Salary": "Dataset Units"
    }

    kpi_items = list(kpi_data.items())

    for start_index in range(0, len(kpi_items), 4):
        current_items = kpi_items[start_index:start_index + 4]
        columns = st.columns(len(current_items))

        for column, (label, value) in zip(columns, current_items):
            formatted_value = format_number(value, decimals=1)

            with column:
                metric_card(
                    label=label,
                    value=formatted_value,
                    note=notes.get(label, "Dataset metric"),
                    icon=icons.get(label, "◈")
                )
