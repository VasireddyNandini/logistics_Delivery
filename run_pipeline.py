"""
Main Data Cleaning Pipeline
Logistics Delivery Performance & Cost Analytics
"""

from pathlib import Path

from src.data_loader import load_data
from src.data_cleaner import clean_data, save_cleaned_data


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent

RAW_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "logistics_data.csv"
)

CLEANED_FILE = (
    PROJECT_ROOT
    / "data"
    / "cleaned"
    / "logistics_cleaned.csv"
)


# ============================================================
# MAIN PIPELINE FUNCTION
# ============================================================

def run_pipeline():
    """
    Run the complete logistics data cleaning pipeline.
    """

    print("=" * 60)
    print("LOGISTICS DATA CLEANING PIPELINE")
    print("=" * 60)

    # --------------------------------------------------------
    # Check input file
    # --------------------------------------------------------

    if not RAW_FILE.exists():

        raise FileNotFoundError(
            f"Raw data file not found:\n{RAW_FILE}"
        )

    print("\n[1] Loading raw data...")

    df = load_data(
        str(RAW_FILE)
    )

    print(
        f"Raw data shape: {df.shape}"
    )

    print(
        f"Duplicate rows: {df.duplicated().sum()}"
    )

    # --------------------------------------------------------
    # Create output directory
    # --------------------------------------------------------

    CLEANED_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # --------------------------------------------------------
    # Clean data
    # --------------------------------------------------------

    print("\n[2] Cleaning data...")

    cleaned_df = clean_data(df)

    print(
        f"Cleaned data shape: {cleaned_df.shape}"
    )

    # --------------------------------------------------------
    # Display derived columns
    # --------------------------------------------------------

    print("\n[3] Derived columns created:")

    derived_columns = [
        "delivery_days",
        "delay_days",
        "cost_per_km",
        "total_logistics_cost",
        "on_time_flag"
    ]

    for column in derived_columns:

        if column in cleaned_df.columns:

            print(f"   ✓ {column}")

        else:

            print(f"   ✗ {column} - NOT FOUND")

    # --------------------------------------------------------
    # Save cleaned data
    # --------------------------------------------------------

    print("\n[4] Saving cleaned data...")

    save_cleaned_data(
        cleaned_df,
        str(CLEANED_FILE)
    )

    # --------------------------------------------------------
    # Final validation
    # --------------------------------------------------------

    print("\n[5] Final validation")

    print(
        f"   Raw rows     : {len(df):,}"
    )

    print(
        f"   Cleaned rows : {len(cleaned_df):,}"
    )

    print(
        f"   Columns      : {len(cleaned_df.columns)}"
    )

    print(
        f"   Output file  : {CLEANED_FILE}"
    )

    print("\n" + "=" * 60)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 60)


# ============================================================
# RUN PIPELINE
# ============================================================

if __name__ == "__main__":
    run_pipeline()