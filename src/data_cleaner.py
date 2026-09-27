"""
Data cleaning functions for the logistics analytics project.
"""

import pandas as pd
import numpy as np


DATE_COLUMNS = [
    "order_date",
    "dispatch_date",
    "expected_delivery_date",
    "actual_delivery_date"
]

NUMERIC_COLUMNS = [
    "distance_km",
    "quantity",
    "weight_kg",
    "shipping_cost",
    "fuel_cost",
    "warehouse_processing_hours",
    "customer_rating"
]


def handle_missing_values(df):
    """Handle missing values according to business rules."""

    df = df.copy()

    # Text columns
    text_columns = [
        "customer_id",
        "warehouse",
        "origin_city",
        "destination_city",
        "product_category",
        "shipping_mode",
        "delivery_partner"
    ]

    for column in text_columns:
        if column in df.columns:
            df[column] = df[column].fillna("Unknown")

    # Numeric columns
    for column in [
        "shipping_cost",
        "fuel_cost",
        "warehouse_processing_hours"
    ]:
        if column in df.columns:
            df[column] = df[column].fillna(df[column].median())

    # Customer rating
    if "customer_rating" in df.columns:
        df["customer_rating"] = df["customer_rating"].fillna(
            df["customer_rating"].median()
        )

    return df


def remove_duplicates(df):
    """Remove duplicate records from the logistics DataFrame."""

    df = df.copy()

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print(f"Removed {before - after} duplicate rows.")

    return df


def clean_text_columns(df):
    """Clean and standardize text columns."""

    df = df.copy()

    text_columns = [
        "order_id",
        "customer_id",
        "warehouse",
        "origin_city",
        "destination_city",
        "product_category",
        "shipping_mode",
        "delivery_partner",
        "delivery_status"
    ]

    for column in text_columns:

        if column in df.columns:

            df[column] = (
                df[column]
                .astype(str)
                .str.strip()
            )

    # Standardize selected categorical columns
    categorical_columns = [
        "warehouse",
        "origin_city",
        "destination_city",
        "product_category",
        "shipping_mode",
        "delivery_partner",
        "delivery_status"
    ]

    for column in categorical_columns:

        if column in df.columns:

            df[column] = (
                df[column]
                .str.title()
            )

    return df


def clean_date_columns(df):
    """Convert required columns into datetime format."""

    df = df.copy()

    for column in DATE_COLUMNS:

        if column in df.columns:

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    return df


def validate_numeric_columns(df):
    """Validate and clean numeric columns."""

    df = df.copy()

    for column in NUMERIC_COLUMNS:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    # Invalid negative values

    if "distance_km" in df.columns:
        df.loc[df["distance_km"] < 0, "distance_km"] = np.nan

    if "quantity" in df.columns:
        df.loc[df["quantity"] <= 0, "quantity"] = np.nan

    if "weight_kg" in df.columns:
        df.loc[df["weight_kg"] < 0, "weight_kg"] = np.nan

    if "shipping_cost" in df.columns:
        df.loc[df["shipping_cost"] < 0, "shipping_cost"] = np.nan

    if "fuel_cost" in df.columns:
        df.loc[df["fuel_cost"] < 0, "fuel_cost"] = np.nan

    if "warehouse_processing_hours" in df.columns:
        df.loc[
            df["warehouse_processing_hours"] < 0,
            "warehouse_processing_hours"
        ] = np.nan

    if "customer_rating" in df.columns:

        df.loc[
            (df["customer_rating"] < 1) |
            (df["customer_rating"] > 5),
            "customer_rating"
        ] = np.nan

    # Fill numeric values after validation

    for column in NUMERIC_COLUMNS:

        if column in df.columns:

            if df[column].isna().any():

                df[column] = df[column].fillna(
                    df[column].median()
                )

    return df


def validate_business_rules(df):
    """Validate logistics business rules."""

    df = df.copy()

    # Required IDs
    if "order_id" in df.columns:
        df = df[df["order_id"].notna()]

    if "customer_id" in df.columns:
        df = df[df["customer_id"].notna()]

    # Dates
    if (
        "dispatch_date" in df.columns
        and "expected_delivery_date" in df.columns
    ):
        invalid_dates = (
            df["expected_delivery_date"]
            < df["dispatch_date"]
        )

        df = df[~invalid_dates]

    return df


def create_derived_columns(df):
    """Create required derived business columns."""

    df = df.copy()

    # Delivery days
    df["delivery_days"] = (
        df["actual_delivery_date"]
        - df["dispatch_date"]
    ).dt.days

    # Delay days
    df["delay_days"] = (
        df["actual_delivery_date"]
        - df["expected_delivery_date"]
    ).dt.days

    # Cost per KM
    df["cost_per_km"] = np.where(
        df["distance_km"] > 0,
        df["shipping_cost"] / df["distance_km"],
        0
    )

    # Total logistics cost
    df["total_logistics_cost"] = (
        df["shipping_cost"]
        + df["fuel_cost"]
    )

    # On-time flag
    df["on_time_flag"] = np.where(
        df["delay_days"] <= 0,
        1,
        0
    )

    return df


def clean_data(df):
    """Run the complete data cleaning process."""

    df = df.copy()

    df = handle_missing_values(df)

    df = remove_duplicates(df)

    df = clean_text_columns(df)

    df = clean_date_columns(df)

    df = validate_numeric_columns(df)

    df = validate_business_rules(df)

    df = create_derived_columns(df)

    return df


def save_cleaned_data(df, output_path):
    """Save the cleaned DataFrame to a CSV file."""

    df.to_csv(
        output_path,
        index=False
    )

    print(
        f"Cleaned data saved successfully to: {output_path}"
    )