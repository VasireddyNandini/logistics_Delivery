"""
Tests for the Logistics Delivery Analytics project.
"""

import os
import pandas as pd

from src.data_loader import load_data
from src.data_cleaner import (
    remove_duplicates,
    clean_data,
    create_derived_columns,
    save_cleaned_data
)

from src.business_analysis import (
    calculate_total_orders,
    calculate_on_time_percentage,
    calculate_return_rate,
    calculate_damage_rate,
    analyze_partner_damage_rate,
    analyze_route_delays,
)


# ============================================================
# FILE PATH
# ============================================================

RAW_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "raw",
    "logistics_data.csv",
)


# ============================================================
# HELPER FUNCTION
# ============================================================

def get_sample_data():
    """
    Load a small sample of the logistics dataset.
    """

    df = load_data(RAW_FILE)

    return df.head(100).copy()


# ============================================================
# TEST 1 - LOAD DATA
# ============================================================

def test_load_data():
    """
    Check whether the CSV file loads correctly.
    """

    df = load_data(RAW_FILE)

    assert isinstance(df, pd.DataFrame)

    assert len(df) > 0


# ============================================================
# TEST 2 - REMOVE DUPLICATES
# ============================================================

def test_remove_duplicates():
    """
    Check whether duplicate rows are removed.
    """

    df = get_sample_data()

    # Add one duplicate row
    duplicate_df = pd.concat(
        [
            df,
            df.iloc[[0]]
        ],
        ignore_index=True
    )

    cleaned_df = remove_duplicates(
        duplicate_df
    )

    assert len(cleaned_df) == len(df)


# ============================================================
# TEST 3 - DERIVED COLUMNS
# ============================================================

def test_create_derived_columns():
    """
    Check whether all required derived columns
    are created correctly.
    """

    df = get_sample_data()

    # Convert date columns
    date_columns = [
        "dispatch_date",
        "expected_delivery_date",
        "actual_delivery_date"
    ]

    for column in date_columns:

        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    # Remove rows with invalid dates
    df = df.dropna(
        subset=date_columns
    )

    result = create_derived_columns(df)

    required_columns = [
        "delivery_days",
        "delay_days",
        "cost_per_km",
        "total_logistics_cost",
        "on_time_flag"
    ]

    for column in required_columns:

        assert column in result.columns


# ============================================================
# TEST 4 - CLEAN DATA
# ============================================================

def test_clean_data():
    """
    Check whether the complete cleaning pipeline
    returns a valid DataFrame.
    """

    df = get_sample_data()

    cleaned_df = clean_data(df)

    assert isinstance(
        cleaned_df,
        pd.DataFrame
    )

    assert len(cleaned_df) > 0

    # Check derived columns
    assert "delivery_days" in cleaned_df.columns

    assert "delay_days" in cleaned_df.columns

    assert "cost_per_km" in cleaned_df.columns

    assert "total_logistics_cost" in cleaned_df.columns

    assert "on_time_flag" in cleaned_df.columns


# ============================================================
# TEST 5 - TOTAL ORDERS
# ============================================================

def test_calculate_total_orders():
    """
    Check total order calculation.
    """

    df = get_sample_data()

    result = calculate_total_orders(df)

    assert isinstance(
        result,
        int
    )

    assert result > 0


# ============================================================
# TEST 6 - ON-TIME PERCENTAGE
# ============================================================

def test_calculate_on_time_percentage():
    """
    Check whether on-time delivery percentage
    is between 0 and 100.
    """

    df = get_sample_data()

    cleaned_df = clean_data(df)

    result = calculate_on_time_percentage(
        cleaned_df
    )

    assert isinstance(
        result,
        float
    )

    assert 0 <= result <= 100


def test_customer_flag_rates_with_yes_no_values():
    """Check rates from text-formatted Yes/No flag columns."""

    df = pd.DataFrame({
        "return_flag": ["Yes", "No", "Yes", "No"],
        "damage_flag": ["No", "Yes", "No", "No"],
        "delivery_partner": ["A", "A", "B", "B"],
    })

    assert calculate_return_rate(df) == 50.0
    assert calculate_damage_rate(df) == 25.0

    partner_rates = analyze_partner_damage_rate(df).set_index(
        "delivery_partner"
    )
    assert partner_rates.loc["A", "damage_rate"] == 50.0
    assert partner_rates.loc["B", "damage_rate"] == 0.0


def test_analyze_route_delays_calculates_delay_rate():
    """Check route delay rate is calculated from delayed shipments."""

    df = pd.DataFrame({
        "origin_city": ["A", "A", "B"],
        "destination_city": ["X", "X", "Y"],
        "delay_days": [2, 0, 0],
        "delivery_status": ["Delayed", "Delivered", "Delivered"],
        "order_id": ["1", "2", "3"],
    })

    result = analyze_route_delays(df).set_index(
        ["origin_city", "destination_city"]
    )

    assert result.loc[("A", "X"), "delay_rate"] == 50.0
    assert result.loc[("B", "Y"), "delay_rate"] == 0.0


# ============================================================
# TEST 7 - SAVE CLEANED DATA
# ============================================================

def test_save_cleaned_data(tmp_path):
    """
    Check whether cleaned data can be saved
    successfully as a CSV file.
    """

    df = get_sample_data()

    cleaned_df = clean_data(df)

    output_file = (
        tmp_path / "test_cleaned.csv"
    )

    save_cleaned_data(
        cleaned_df,
        output_file
    )

    assert os.path.exists(
        output_file
    )

    # Check saved file can be read
    saved_df = pd.read_csv(
        output_file
    )

    assert len(saved_df) > 0