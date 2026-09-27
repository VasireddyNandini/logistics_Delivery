"""
Business analysis and KPI functions.
"""

import pandas as pd


# ============================================================
# BASIC KPIs
# ============================================================

def calculate_total_orders(df):
    """Return the number of unique orders."""
    return df["order_id"].nunique()


def calculate_total_delivered(df):
    """Return the number of delivered orders."""

    return (
        df["delivery_status"]
        .eq("Delivered")
        .sum()
    )


def calculate_total_delayed(df):
    """Return the number of delayed orders."""

    return (
        df["delivery_status"]
        .eq("Delayed")
        .sum()
    )


def calculate_on_time_percentage(df):
    """Return the percentage of delivered orders that were on time."""

    delivered = calculate_total_delivered(df)

    if delivered == 0:
        return 0.0

    on_time = (
        df.loc[
            df["delivery_status"] == "Delivered",
            "on_time_flag"
        ].sum()
    )

    return (on_time / delivered) * 100


def calculate_average_delivery_days(df):
    """Return the average delivery duration."""

    return df["delivery_days"].mean()


def calculate_average_delay_days(df):
    """Return the average delay for delayed shipments."""

    delayed = df[df["delay_days"] > 0]

    if delayed.empty:
        return 0.0

    return delayed["delay_days"].mean()


# ============================================================
# COST KPIs
# ============================================================

def calculate_total_shipping_cost(df):
    """Return total shipping cost."""
    return df["shipping_cost"].sum()


def calculate_average_shipping_cost(df):
    """Return average shipping cost."""
    return df["shipping_cost"].mean()


def calculate_total_fuel_cost(df):
    """Return total fuel cost."""
    return df["fuel_cost"].sum()


def calculate_total_logistics_cost(df):
    """Return total logistics cost."""
    return df["total_logistics_cost"].sum()


def calculate_average_logistics_cost(df):
    """Return average logistics cost."""
    return df["total_logistics_cost"].mean()


def calculate_average_cost_per_km(df):
    """Return average cost per kilometer."""
    return df["cost_per_km"].mean()


# ============================================================
# ROUTE ANALYSIS
# ============================================================

def analyze_route_performance(df):
    """Analyze shipment performance by route."""

    return (
        df.groupby(
            ["origin_city", "destination_city"]
        )
        .agg(
            shipments=("order_id", "nunique"),
            average_delivery_days=("delivery_days", "mean"),
            on_time_percentage=("on_time_flag", "mean")
        )
        .reset_index()
    )


def analyze_route_cost(df):
    """Analyze logistics cost by route."""

    return (
        df.groupby(
            ["origin_city", "destination_city"]
        )
        .agg(
            total_cost=("total_logistics_cost", "sum"),
            average_cost=("total_logistics_cost", "mean"),
            cost_per_km=("cost_per_km", "mean")
        )
        .reset_index()
    )


def analyze_route_delays(df):
    """Analyze delays by route."""

    return (
        df.groupby(
            ["origin_city", "destination_city"]
        )
        .agg(
            average_delay=("delay_days", "mean"),
            delayed_shipments=(
                "delivery_status",
                lambda x: (x == "Delayed").sum()
            ),
            shipments=("order_id", "nunique")
        )
        .reset_index()
        .assign(
            delay_rate=lambda routes: (
                routes["delayed_shipments"]
                .div(routes["shipments"])
                .mul(100)
            )
        )
    )


# ============================================================
# WAREHOUSE ANALYSIS
# ============================================================

def analyze_warehouse_performance(df):
    """Analyze warehouse shipment performance."""

    return (
        df.groupby("warehouse")
        .agg(
            orders=("order_id", "nunique"),
            average_processing_hours=(
                "warehouse_processing_hours",
                "mean"
            ),
            on_time_percentage=(
                "on_time_flag",
                "mean"
            )
        )
        .reset_index()
    )


def analyze_warehouse_delays(df):
    """Analyze delays by warehouse."""

    return (
        df.groupby("warehouse")
        .agg(
            average_delay=("delay_days", "mean"),
            delay_percentage=(
                "delivery_status",
                lambda x: (x == "Delayed").mean() * 100
            )
        )
        .reset_index()
    )


def analyze_warehouse_processing_time(df):
    """Analyze warehouse processing time."""

    return (
        df.groupby("warehouse")
        ["warehouse_processing_hours"]
        .mean()
        .reset_index(
            name="average_processing_hours"
        )
    )


# ============================================================
# SHIPPING MODE ANALYSIS
# ============================================================

def analyze_shipping_mode(df):
    """Analyze shipment volume by shipping mode."""

    return (
        df.groupby("shipping_mode")
        .agg(
            shipments=("order_id", "nunique"),
            average_delivery_days=(
                "delivery_days",
                "mean"
            )
        )
        .reset_index()
    )


def analyze_shipping_mode_cost(df):
    """Analyze shipping cost by transportation mode."""

    return (
        df.groupby("shipping_mode")
        .agg(
            total_cost=(
                "total_logistics_cost",
                "sum"
            ),
            average_cost=(
                "total_logistics_cost",
                "mean"
            )
        )
        .reset_index()
    )


def analyze_shipping_mode_delays(df):
    """Analyze delays by shipping mode."""

    return (
        df.groupby("shipping_mode")
        .agg(
            delay_percentage=(
                "delivery_status",
                lambda x: (x == "Delayed").mean() * 100
            ),
            average_delay=(
                "delay_days",
                "mean"
            )
        )
        .reset_index()
    )


# ============================================================
# DELIVERY PARTNER ANALYSIS
# ============================================================

def analyze_delivery_partner(df):
    """Analyze delivery partner performance."""

    return (
        df.groupby("delivery_partner")
        .agg(
            shipments=("order_id", "nunique"),
            on_time_percentage=(
                "on_time_flag",
                lambda x: x.mean() * 100
            )
        )
        .reset_index()
    )


def analyze_partner_cost(df):
    """Analyze delivery partner cost."""

    return (
        df.groupby("delivery_partner")
        .agg(
            average_cost=(
                "total_logistics_cost",
                "mean"
            ),
            total_cost=(
                "total_logistics_cost",
                "sum"
            )
        )
        .reset_index()
    )


def analyze_partner_delays(df):
    """Analyze delivery partner delays."""

    return (
        df.groupby("delivery_partner")
        .agg(
            delay_percentage=(
                "delivery_status",
                lambda x: (x == "Delayed").mean() * 100
            ),
            average_delay=("delay_days", "mean")
        )
        .reset_index()
    )


def analyze_partner_damage_rate(df):
    """Analyze damage rate by delivery partner."""

    return (
        df.groupby("delivery_partner")
        .agg(
            damage_rate=(
                "damage_flag",
                lambda flags: flags.eq("Yes").mean() * 100
            )
        )
        .reset_index()
    )


# ============================================================
# CUSTOMER ANALYSIS
# ============================================================

def calculate_average_customer_rating(df):
    """Return average customer rating."""
    return df["customer_rating"].mean()


def calculate_return_rate(df):
    """Return shipment return percentage."""

    return df["return_flag"].eq("Yes").mean() * 100


def calculate_damage_rate(df):
    """Return shipment damage percentage."""

    return df["damage_flag"].eq("Yes").mean() * 100