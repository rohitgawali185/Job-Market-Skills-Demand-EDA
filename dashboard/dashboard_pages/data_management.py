
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import (
    load_uploaded_csv,
    get_dataset_quality,
    get_column_summary
)

from utils.helpers import (
    hero_section,
    section_heading,
    metric_card,
    format_number,
    show_table,
    show_chart
)


MAX_FILE_SIZE_MB = 200


def show(data):

    hero_section(
        eyebrow="DATA OPERATIONS CENTER",
        title="Data Management",
        description=(
            "Upload, inspect, validate and prepare CSV datasets "
            "through an interactive data quality workspace."
        )
    )

    # FILE UPLOAD
    section_heading(
        eyebrow="DATA INGESTION",
        title="Upload Your Dataset",
        description=(
            "Import a CSV file for independent analysis without "
            "modifying the original project datasets."
        )
    )

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        key="jobscope_csv_upload",
        help="Maximum supported file size: 200 MB"
    )

    if uploaded_file is not None:

        file_size_mb = uploaded_file.size / (1024 * 1024)

        if file_size_mb > MAX_FILE_SIZE_MB:
            st.error(
                f"File size is {file_size_mb:.1f} MB. "
                f"Maximum supported size is {MAX_FILE_SIZE_MB} MB."
            )
            return

        if (
            st.session_state.get("uploaded_file_name")
            != uploaded_file.name
            or st.session_state.get("uploaded_file_size")
            != uploaded_file.size
        ):
            with st.spinner("Reading and validating your CSV..."):
                uploaded_df = load_uploaded_csv(uploaded_file)

                if not uploaded_df.empty:
                    st.session_state["uploaded_original_df"] = uploaded_df
                    st.session_state["uploaded_file_name"] = uploaded_file.name
                    st.session_state["uploaded_file_size"] = uploaded_file.size
                    st.session_state["uploaded_clean_df"] = uploaded_df.copy()

        if "uploaded_original_df" not in st.session_state:
            st.error("Unable to load the uploaded CSV file.")
            return

        original_df = st.session_state["uploaded_original_df"]

        if original_df.empty:
            st.error("The uploaded CSV contains no records.")
            return

        st.success(
            f"Successfully loaded: {uploaded_file.name}"
        )

        st.caption(
            f"File size: {file_size_mb:.2f} MB"
        )

    else:
        st.info(
            "Upload a CSV file to activate the data management workspace."
        )

        if "uploaded_original_df" not in st.session_state:
            return

        original_df = st.session_state["uploaded_original_df"]

    st.markdown("---")

    # DATASET QUALITY
    section_heading(
        eyebrow="DATA QUALITY MONITOR",
        title="Dataset Health Overview",
        description="Inspect the uploaded dataset before analysis."
    )

    quality = get_dataset_quality(original_df)

    columns = st.columns(4)

    metrics = [
        ("Total Rows", format_number(quality["rows"]), "Dataset records", "▦"),
        ("Total Columns", format_number(quality["columns"]), "Available variables", "◇"),
        ("Missing Values", format_number(quality["missing_values"]), "Null or empty cells", "⚠"),
        ("Duplicate Rows", format_number(quality["duplicate_rows"]), "Repeated records", "◈")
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

    # DATA PREVIEW
    section_heading(
        eyebrow="RECORD EXPLORER",
        title="Dataset Preview"
    )

    preview_rows = st.selectbox(
        "Number of rows to preview",
        options=[10, 25, 50, 100],
        index=1
    )

    show_table(
        original_df.head(preview_rows),
        height=420
    )

    st.markdown("---")

    # COLUMN SUMMARY
    section_heading(
        eyebrow="SCHEMA INSPECTION",
        title="Column-Level Data Quality"
    )

    column_summary = get_column_summary(original_df)

    show_table(
        column_summary,
        height=400
    )

    # MISSING VALUE ANALYSIS
    st.markdown("---")

    section_heading(
        eyebrow="MISSING VALUE ANALYSIS",
        title="Missing Values by Column"
    )

    missing_summary = column_summary[
        column_summary["Missing Values"] > 0
    ].sort_values(
        "Missing Values",
        ascending=False
    )

    if missing_summary.empty:
        st.success("Excellent! No missing values found.")
    else:
        fig = px.bar(
            missing_summary,
            x="Column",
            y="Missing Values",
            title="Missing Values Distribution",
            color="Missing Values",
            color_continuous_scale=["#38BDF8", "#8B5CF6"]
        )

        show_chart(fig, height=430)

    st.markdown("---")

    # DATA CLEANING
    section_heading(
        eyebrow="DATA PREPARATION",
        title="Cleaning Operations",
        description=(
            "Create a cleaned working copy while keeping the "
            "original uploaded dataset unchanged."
        )
    )

    clean_df = st.session_state.get(
        "uploaded_clean_df",
        original_df.copy()
    )

    left, right = st.columns(2)

    with left:
        remove_duplicates = st.checkbox(
            "Remove duplicate rows",
            value=False
        )

    with right:
        drop_empty_rows = st.checkbox(
            "Remove completely empty rows",
            value=False
        )

    if st.button(
        "Apply Cleaning Operations",
        type="primary",
        use_container_width=True
    ):
        clean_df = original_df.copy()

        if remove_duplicates:
            clean_df = clean_df.drop_duplicates()

        if drop_empty_rows:
            clean_df = clean_df.dropna(how="all")

        st.session_state["uploaded_clean_df"] = clean_df

        st.success(
            "Cleaning operations applied to the working copy."
        )

    clean_df = st.session_state.get(
        "uploaded_clean_df",
        original_df.copy()
    )

    original_duplicates = int(original_df.duplicated().sum())
    cleaned_duplicates = int(clean_df.duplicated().sum())

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        metric_card(
            "Original Rows",
            format_number(len(original_df)),
            "Before cleaning",
            "▦"
        )

    with result_col2:
        metric_card(
            "Cleaned Rows",
            format_number(len(clean_df)),
            "Current working copy",
            "◇"
        )

    with result_col3:
        metric_card(
            "Duplicates Remaining",
            format_number(cleaned_duplicates),
            f"Originally: {original_duplicates:,}",
            "◈"
        )

    st.markdown("---")

    # QUICK EDA
    section_heading(
        eyebrow="EXPLORATORY DATA ANALYSIS",
        title="Quick EDA Workspace",
        description="Explore numeric and categorical variables."
    )

    numeric_columns = clean_df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = clean_df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    if numeric_columns:

        selected_numeric = st.selectbox(
            "Select a numeric column",
            numeric_columns,
            key="quick_eda_numeric"
        )

        numeric_data = pd.to_numeric(
            clean_df[selected_numeric],
            errors="coerce"
        ).dropna()

        if not numeric_data.empty:

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:
                fig = px.histogram(
                    numeric_data,
                    x=selected_numeric,
                    title=f"Distribution of {selected_numeric}",
                    color_discrete_sequence=["#8B5CF6"],
                    nbins=30
                )

                show_chart(fig, height=380)

            with chart_col2:
                fig = px.box(
                    numeric_data,
                    y=selected_numeric,
                    title=f"Spread of {selected_numeric}",
                    color_discrete_sequence=["#38BDF8"]
                )

                show_chart(fig, height=380)

            statistics = numeric_data.describe().reset_index()
            statistics.columns = ["Statistic", "Value"]

            show_table(statistics, height=280)

    else:
        st.info("No numeric columns available for numeric analysis.")

    if categorical_columns:

        selected_category = st.selectbox(
            "Select a categorical column",
            categorical_columns,
            key="quick_eda_category"
        )

        category_counts = (
            clean_df[selected_category]
            .fillna("Missing")
            .astype(str)
            .value_counts()
            .head(15)
            .reset_index()
        )

        category_counts.columns = [
            selected_category,
            "Record Count"
        ]

        fig = px.bar(
            category_counts.sort_values("Record Count"),
            x="Record Count",
            y=selected_category,
            orientation="h",
            title=f"Top Categories: {selected_category}",
            color_discrete_sequence=["#2DD4BF"]
        )

        show_chart(fig, height=430)

    st.markdown("---")

    # DOWNLOAD
    section_heading(
        eyebrow="EXPORT CENTER",
        title="Download Cleaned Dataset"
    )

    csv_data = clean_df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Download Cleaned CSV",
        data=csv_data,
        file_name="jobscope_cleaned_dataset.csv",
        mime="text/csv",
        type="primary",
        use_container_width=True
    )

    if st.button(
        "Reset Uploaded Dataset",
        use_container_width=True
    ):
        for key in [
            "uploaded_original_df",
            "uploaded_file_name",
            "uploaded_file_size",
            "uploaded_clean_df"
        ]:
            st.session_state.pop(key, None)

        st.rerun()
