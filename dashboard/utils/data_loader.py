
from pathlib import Path
import pandas as pd
import streamlit as st

# =====================================================
# JOBSCOPE ANALYTICS - CENTRAL DATA LOADER
# =====================================================

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"


@st.cache_data(show_spinner=False)
def load_processed_data():
    """
    Load all processed CSV files into a dictionary.
    Dictionary keys are lowercase filenames without extension.
    """

    data = {}

    if not PROCESSED_DIR.exists():
        return data

    for file_path in PROCESSED_DIR.glob("*.csv"):
        try:
            df = pd.read_csv(file_path)

            data[file_path.stem.lower()] = df

        except Exception as error:
            st.warning(
                f"Could not load {file_path.name}: {error}"
            )

    return data


def get_data(data, *keywords):
    """
    Return the first DataFrame whose filename contains
    all supplied keywords.
    """

    for filename, df in data.items():

        if all(
            keyword.lower() in filename.lower()
            for keyword in keywords
        ):
            return df.copy()

    return pd.DataFrame()


def get_file_inventory():
    """
    Return metadata for files in raw and processed folders.
    """

    records = []

    folders = [
        ("Raw Dataset", RAW_DIR),
        ("Processed Dataset", PROCESSED_DIR)
    ]

    for folder_name, folder_path in folders:

        if not folder_path.exists():
            continue

        for file_path in folder_path.rglob("*"):

            if not file_path.is_file():
                continue

            records.append({
                "Dataset Type": folder_name,
                "File Name": file_path.name,
                "Format": file_path.suffix.upper().replace(".", ""),
                "Size (MB)": round(
                    file_path.stat().st_size / (1024 * 1024), 2
                ),
                "Location": str(
                    file_path.relative_to(BASE_DIR)
                )
            })

    return pd.DataFrame(records)


def load_uploaded_csv(uploaded_file):
    """
    Safely read a user-uploaded CSV into a DataFrame.
    This function does not modify project datasets.
    """

    if uploaded_file is None:
        return pd.DataFrame()

    try:
        uploaded_file.seek(0)

        try:
            df = pd.read_csv(uploaded_file, encoding="utf-8")
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            df = pd.read_csv(uploaded_file, encoding="latin1")

        return df

    except Exception as error:
        st.error(f"Unable to read CSV: {error}")
        return pd.DataFrame()


def get_dataset_quality(df):
    """
    Generate a basic data quality summary.
    """

    if df.empty:
        return {
            "rows": 0,
            "columns": 0,
            "missing_values": 0,
            "duplicate_rows": 0
        }

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    }


def get_column_summary(df):
    """
    Generate column-level data quality information.
    """

    if df.empty:
        return pd.DataFrame()

    summary = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [
            str(dtype) for dtype in df.dtypes
        ],
        "Non-Null Count": [
            int(df[column].notna().sum())
            for column in df.columns
        ],
        "Missing Values": [
            int(df[column].isna().sum())
            for column in df.columns
        ],
        "Missing (%)": [
            round(df[column].isna().mean() * 100, 2)
            for column in df.columns
        ],
        "Unique Values": [
            int(df[column].nunique(dropna=True))
            for column in df.columns
        ]
    })

    return summary
