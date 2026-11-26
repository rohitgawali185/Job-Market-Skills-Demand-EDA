
import streamlit as st

from utils.data_loader import get_file_inventory
from utils.helpers import (
    hero_section,
    section_heading,
    metric_card,
    format_number,
    show_table
)


def show(data):
    hero_section(
        eyebrow="DATA FOUNDATION",
        title="Dataset Overview",
        description=(
            "Explore the structure, coverage and inventory of the "
            "JobScope Analytics data ecosystem."
        )
    )

    inventory = get_file_inventory()

    if inventory.empty:
        st.warning("No dataset files found in the project directories.")
        return

    # DATASET SUMMARY
    section_heading(
        eyebrow="DATA INVENTORY",
        title="Dataset Summary",
        description="High-level statistics across raw and processed files."
    )

    total_files = len(inventory)
    raw_files = int(
        (inventory["Dataset Type"] == "Raw Dataset").sum()
    )
    processed_files = int(
        (inventory["Dataset Type"] == "Processed Dataset").sum()
    )
    total_size = inventory["Size (MB)"].sum()

    columns = st.columns(4)

    metrics = [
        ("Total Files", format_number(total_files), "Available CSV and data files", "▦"),
        ("Raw Files", format_number(raw_files), "Original source files", "◉"),
        ("Processed Files", format_number(processed_files), "Analysis-ready files", "◇"),
        ("Storage Size", f"{total_size:,.1f} MB", "Combined file size", "◈")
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

    # FILE DISTRIBUTION
    section_heading(
        eyebrow="STORAGE ANALYTICS",
        title="Raw vs Processed Data",
        description="Understand the distribution of project data files."
    )

    left, right = st.columns(2)

    with left:
        import plotly.express as px
        from utils.helpers import show_chart

        distribution = (
            inventory.groupby("Dataset Type")
            .size()
            .reset_index(name="File Count")
        )

        fig = px.pie(
            distribution,
            names="Dataset Type",
            values="File Count",
            hole=0.62,
            title="File Distribution",
            color_discrete_sequence=["#8B5CF6", "#38BDF8"]
        )

        show_chart(fig, height=380)

    with right:
        size_distribution = (
            inventory.groupby("Dataset Type")["Size (MB)"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            size_distribution,
            x="Dataset Type",
            y="Size (MB)",
            title="Storage by Dataset Type",
            color="Dataset Type",
            color_discrete_sequence=["#8B5CF6", "#38BDF8"]
        )

        show_chart(fig, height=380)

    st.markdown("---")

    # FILE INVENTORY
    section_heading(
        eyebrow="FILE EXPLORER",
        title="Complete Dataset Inventory",
        description="Browse all discovered files and their storage details."
    )

    search = st.text_input(
        "Search dataset files",
        placeholder="Enter a file name..."
    )

    filtered_inventory = inventory.copy()

    if search:
        filtered_inventory = filtered_inventory[
            filtered_inventory["File Name"]
            .str.contains(search, case=False, na=False)
        ]

    show_table(
        filtered_inventory.sort_values(
            "Size (MB)",
            ascending=False
        ),
        height=450
    )

    st.caption(
        f"Displaying {len(filtered_inventory):,} of {total_files:,} files."
    )

    st.markdown("---")

    # RAW AND PROCESSED DETAILS
    section_heading(
        eyebrow="DATA LAYERS",
        title="Understanding the Data Architecture"
    )

    raw_col, processed_col = st.columns(2)

    with raw_col:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">◉</div>
                <div class="feature-title">Raw Data Layer</div>
                <div class="feature-description">
                    Original source datasets retained for data integrity,
                    validation and reproducible analysis.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with processed_col:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">◇</div>
                <div class="feature-title">Processed Data Layer</div>
                <div class="feature-description">
                    Cleaned, transformed and aggregated datasets
                    prepared for analytical reporting.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
