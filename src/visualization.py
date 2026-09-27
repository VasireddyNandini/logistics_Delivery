"""
Visualization functions for logistics analytics with vibrant color palettes.
"""

import matplotlib.pyplot as plt
import seaborn as sns

# Set global Seaborn theme for cleaner aesthetic
sns.set_theme(style="whitegrid")


def plot_delivery_status(df):
    """Plot delivery status distribution."""
    plt.figure(figsize=(8, 5))

    ax = sns.countplot(
        data=df,
        x="delivery_status",
        hue="delivery_status",
        palette="Set2",
        legend=False,
    )

    ax.set_title("Delivery Status Distribution", fontsize=14, fontweight="bold")
    ax.set_xlabel("Delivery Status", fontsize=11)
    ax.set_ylabel("Number of Shipments", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_monthly_orders(df):
    """Plot monthly order trend."""
    temp = df.copy()

    temp["month"] = temp["order_date"].dt.to_period("M").astype(str)

    monthly = temp.groupby("month").size().reset_index(name="orders")

    plt.figure(figsize=(10, 5))

    sns.lineplot(
        data=monthly,
        x="month",
        y="orders",
        marker="o",
        markersize=8,
        color="#2b5c8f",
        linewidth=2.5,
    )

    plt.title("Monthly Order Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Month", fontsize=11)
    plt.ylabel("Orders", fontsize=11)
    plt.xticks(rotation=45)

    plt.tight_layout()
    return plt.gcf()


def plot_monthly_delivery_performance(df):
    """Plot monthly delivery performance."""
    temp = df.copy()

    temp["month"] = temp["order_date"].dt.to_period("M").astype(str)

    monthly = (
        temp.groupby("month")["on_time_flag"]
        .mean()
        .mul(100)
        .reset_index(name="on_time_percentage")
    )

    plt.figure(figsize=(10, 5))

    sns.lineplot(
        data=monthly,
        x="month",
        y="on_time_percentage",
        marker="o",
        markersize=8,
        color="#2ca02c",
        linewidth=2.5,
    )

    plt.title("Monthly Delivery Performance", fontsize=14, fontweight="bold")
    plt.xlabel("Month", fontsize=11)
    plt.ylabel("On-Time Percentage", fontsize=11)
    plt.xticks(rotation=45)

    plt.tight_layout()
    return plt.gcf()


def plot_delay_by_warehouse(df):
    """Plot delay percentage by warehouse."""
    plt.figure(figsize=(8, 5))

    temp = df.groupby("warehouse")["delay_days"].mean().reset_index()

    sns.barplot(
        data=temp,
        x="warehouse",
        y="delay_days",
        hue="warehouse",
        palette="Spectral",
        legend=False,
    )

    plt.title("Average Delay by Warehouse", fontsize=14, fontweight="bold")
    plt.xlabel("Warehouse", fontsize=11)
    plt.ylabel("Average Delay Days", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_delay_by_shipping_mode(df):
    """Plot delay percentage by shipping mode."""
    plt.figure(figsize=(8, 5))

    temp = df.groupby("shipping_mode")["delay_days"].mean().reset_index()

    sns.barplot(
        data=temp,
        x="shipping_mode",
        y="delay_days",
        hue="shipping_mode",
        palette="coolwarm",
        legend=False,
    )

    plt.title("Average Delay by Shipping Mode", fontsize=14, fontweight="bold")
    plt.xlabel("Shipping Mode", fontsize=11)
    plt.ylabel("Average Delay Days", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_delay_by_route(df):
    """Plot average delay by route."""
    temp = df.copy()

    temp["route"] = (
        temp["origin_city"] + " → " + temp["destination_city"]
    )

    temp = (
        temp.groupby("route")["delay_days"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=temp,
        x="delay_days",
        y="route",
        hue="route",
        palette="Reds_r",
        legend=False,
    )

    plt.title("Top Routes by Average Delay", fontsize=14, fontweight="bold")
    plt.xlabel("Average Delay Days", fontsize=11)
    plt.ylabel("Route", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_delay_distribution(df):
    """Plot delay distribution."""
    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x="delay_days",
        bins=20,
        kde=True,
        color="#9b59b6",
        line_kws={"linewidth": 2},
    )

    plt.title("Delay Distribution", fontsize=14, fontweight="bold")
    plt.xlabel("Delay Days", fontsize=11)
    plt.ylabel("Number of Shipments", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_cost_by_shipping_mode(df):
    """Plot logistics cost by shipping mode."""
    plt.figure(figsize=(8, 5))

    temp = (
        df.groupby("shipping_mode")["total_logistics_cost"]
        .mean()
        .reset_index()
    )

    sns.barplot(
        data=temp,
        x="shipping_mode",
        y="total_logistics_cost",
        hue="shipping_mode",
        palette="viridis",
        legend=False,
    )

    plt.title("Average Cost by Shipping Mode", fontsize=14, fontweight="bold")
    plt.xlabel("Shipping Mode", fontsize=11)
    plt.ylabel("Average Logistics Cost", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_cost_by_route(df):
    """Plot cost by route."""
    temp = df.copy()

    temp["route"] = (
        temp["origin_city"] + " → " + temp["destination_city"]
    )

    temp = (
        temp.groupby("route")["total_logistics_cost"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=temp,
        x="total_logistics_cost",
        y="route",
        hue="route",
        palette="magma",
        legend=False,
    )

    plt.title(
        "Top Routes by Average Logistics Cost", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Average Logistics Cost", fontsize=11)
    plt.ylabel("Route", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_cost_trend(df):
    """Plot monthly logistics cost trend."""
    temp = df.copy()

    temp["month"] = temp["order_date"].dt.to_period("M").astype(str)

    monthly = (
        temp.groupby("month")["total_logistics_cost"].sum().reset_index()
    )

    plt.figure(figsize=(10, 5))

    sns.lineplot(
        data=monthly,
        x="month",
        y="total_logistics_cost",
        marker="o",
        markersize=8,
        color="#e67e22",
        linewidth=2.5,
    )

    plt.title("Monthly Logistics Cost Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Month", fontsize=11)
    plt.ylabel("Total Logistics Cost", fontsize=11)
    plt.xticks(rotation=45)

    plt.tight_layout()
    return plt.gcf()


def plot_orders_by_warehouse(df):
    """Plot orders by warehouse."""
    plt.figure(figsize=(8, 5))

    temp = df.groupby("warehouse").size().reset_index(name="orders")

    sns.barplot(
        data=temp,
        x="warehouse",
        y="orders",
        hue="warehouse",
        palette="crest",
        legend=False,
    )

    plt.title("Orders by Warehouse", fontsize=14, fontweight="bold")
    plt.xlabel("Warehouse", fontsize=11)
    plt.ylabel("Orders", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_processing_time_by_warehouse(df):
    """Plot warehouse processing time."""
    plt.figure(figsize=(8, 5))

    temp = (
        df.groupby("warehouse")["warehouse_processing_hours"]
        .mean()
        .reset_index()
    )

    sns.barplot(
        data=temp,
        x="warehouse",
        y="warehouse_processing_hours",
        hue="warehouse",
        palette="flare",
        legend=False,
    )

    plt.title(
        "Average Processing Time by Warehouse", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Warehouse", fontsize=11)
    plt.ylabel("Processing Hours", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_shipments_by_partner(df):
    """Plot shipments by delivery partner."""
    plt.figure(figsize=(8, 5))

    temp = df.groupby("delivery_partner").size().reset_index(name="shipments")

    sns.barplot(
        data=temp,
        x="delivery_partner",
        y="shipments",
        hue="delivery_partner",
        palette="Set3",
        legend=False,
    )

    plt.title("Shipments by Delivery Partner", fontsize=14, fontweight="bold")
    plt.xlabel("Delivery Partner", fontsize=11)
    plt.ylabel("Shipments", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_partner_delivery_performance(df):
    """Plot partner delivery performance."""
    plt.figure(figsize=(8, 5))

    temp = (
        df.groupby("delivery_partner")["on_time_flag"]
        .mean()
        .mul(100)
        .reset_index(name="on_time_percentage")
    )

    sns.barplot(
        data=temp,
        x="delivery_partner",
        y="on_time_percentage",
        hue="delivery_partner",
        palette="YlGnBu",
        legend=False,
    )

    plt.title(
        "Partner Delivery Performance", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Delivery Partner", fontsize=11)
    plt.ylabel("On-Time Percentage", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_partner_cost(df):
    """Plot partner cost comparison."""
    plt.figure(figsize=(8, 5))

    temp = (
        df.groupby("delivery_partner")["total_logistics_cost"]
        .mean()
        .reset_index()
    )

    sns.barplot(
        data=temp,
        x="delivery_partner",
        y="total_logistics_cost",
        hue="delivery_partner",
        palette="cubehelix",
        legend=False,
    )

    plt.title("Partner Cost Comparison", fontsize=14, fontweight="bold")
    plt.xlabel("Delivery Partner", fontsize=11)
    plt.ylabel("Average Logistics Cost", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_customer_rating_distribution(df):
    """Plot customer rating distribution."""
    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x="customer_rating",
        bins=5,
        discrete=True,
        color="#3498db",
        edgecolor="black",
    )

    plt.title("Customer Rating Distribution", fontsize=14, fontweight="bold")
    plt.xlabel("Customer Rating", fontsize=11)
    plt.ylabel("Number of Customers", fontsize=11)

    plt.tight_layout()
    return plt.gcf()


def plot_rating_by_delivery_status(df):
    """Plot customer rating by delivery status."""
    plt.figure(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="delivery_status",
        y="customer_rating",
        hue="delivery_status",
        palette="Pastel1",
        legend=False,
    )

    plt.title(
        "Customer Rating by Delivery Status", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Delivery Status", fontsize=11)
    plt.ylabel("Customer Rating", fontsize=11)

    plt.tight_layout()
    return plt.gcf()