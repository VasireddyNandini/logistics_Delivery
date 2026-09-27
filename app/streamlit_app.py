"""
Streamlit Dashboard
Logistics Delivery Performance & Cost Analytics
"""

import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


# ============================================================
# PROJECT PATH
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ============================================================
# IMPORT BUSINESS FUNCTIONS
# ============================================================

from src.business_analysis import (
    calculate_total_orders,
    calculate_total_delivered,
    calculate_total_delayed,
    calculate_on_time_percentage,
    calculate_average_delivery_days,
    calculate_average_delay_days,
    calculate_total_shipping_cost,
    calculate_total_fuel_cost,
    calculate_total_logistics_cost,
    calculate_average_logistics_cost,
    calculate_average_cost_per_km,
    calculate_average_customer_rating,
    calculate_return_rate,
    calculate_damage_rate,
)


# ============================================================
# IMPORT VISUALIZATION FUNCTIONS
# ============================================================

from src.visualization import (
    plot_delivery_status,
    plot_monthly_orders,
    plot_monthly_delivery_performance,
    plot_delay_by_warehouse,
    plot_delay_by_shipping_mode,
    plot_delay_by_route,
    plot_delay_distribution,
    plot_cost_by_shipping_mode,
    plot_cost_by_route,
    plot_cost_trend,
    plot_orders_by_warehouse,
    plot_processing_time_by_warehouse,
    plot_shipments_by_partner,
    plot_partner_delivery_performance,
    plot_partner_cost,
    plot_customer_rating_distribution,
    plot_rating_by_delivery_status,
)


# ============================================================
# DATA PATH
# ============================================================

CLEANED_FILE = (
    PROJECT_ROOT
    / "data"
    / "cleaned"
    / "logistics_cleaned.csv"
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Logistics Analytics Dashboard",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_dashboard_data():
    """
    Load cleaned logistics data.
    """

    if not CLEANED_FILE.exists():
        st.error(
            "Cleaned data file not found. "
            "Please run run_pipeline.py first."
        )
        st.stop()

    df = pd.read_csv(
        CLEANED_FILE,
        parse_dates=[
            "order_date",
            "dispatch_date",
            "expected_delivery_date",
            "actual_delivery_date"
        ]
    )

    return df


# ============================================================
# SIDEBAR FILTERS
# ============================================================

def show_sidebar_filters(df):
    """
    Display sidebar filters and return filtered data.
    """

    st.sidebar.header("🔎 Dashboard Filters")

    # --------------------------------------------------------
    # Warehouse
    # --------------------------------------------------------

    warehouse_options = [
        "All"
    ] + sorted(
        df["warehouse"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_warehouse = st.sidebar.selectbox(
        "Warehouse",
        warehouse_options
    )

    # --------------------------------------------------------
    # Origin City
    # --------------------------------------------------------

    origin_options = [
        "All"
    ] + sorted(
        df["origin_city"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_origin = st.sidebar.selectbox(
        "Origin City",
        origin_options
    )

    # --------------------------------------------------------
    # Destination City
    # --------------------------------------------------------

    destination_options = [
        "All"
    ] + sorted(
        df["destination_city"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_destination = st.sidebar.selectbox(
        "Destination City",
        destination_options
    )

    # --------------------------------------------------------
    # Shipping Mode
    # --------------------------------------------------------

    shipping_options = [
        "All"
    ] + sorted(
        df["shipping_mode"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_shipping = st.sidebar.selectbox(
        "Shipping Mode",
        shipping_options
    )

    # --------------------------------------------------------
    # Delivery Partner
    # --------------------------------------------------------

    partner_options = [
        "All"
    ] + sorted(
        df["delivery_partner"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_partner = st.sidebar.selectbox(
        "Delivery Partner",
        partner_options
    )

    # --------------------------------------------------------
    # Delivery Status
    # --------------------------------------------------------

    status_options = [
        "All"
    ] + sorted(
        df["delivery_status"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_status = st.sidebar.selectbox(
        "Delivery Status",
        status_options
    )

    # --------------------------------------------------------
    # Date Filter
    # --------------------------------------------------------

    min_date = df["order_date"].min().date()
    max_date = df["order_date"].max().date()

    selected_dates = st.sidebar.date_input(
        "Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    # --------------------------------------------------------
    # Apply Filters
    # --------------------------------------------------------

    filtered_df = df.copy()

    if selected_warehouse != "All":

        filtered_df = filtered_df[
            filtered_df["warehouse"]
            == selected_warehouse
        ]

    if selected_origin != "All":

        filtered_df = filtered_df[
            filtered_df["origin_city"]
            == selected_origin
        ]

    if selected_destination != "All":

        filtered_df = filtered_df[
            filtered_df["destination_city"]
            == selected_destination
        ]

    if selected_shipping != "All":

        filtered_df = filtered_df[
            filtered_df["shipping_mode"]
            == selected_shipping
        ]

    if selected_partner != "All":

        filtered_df = filtered_df[
            filtered_df["delivery_partner"]
            == selected_partner
        ]

    if selected_status != "All":

        filtered_df = filtered_df[
            filtered_df["delivery_status"]
            == selected_status
        ]

    # Date filtering
    if len(selected_dates) == 2:

        start_date = pd.Timestamp(
            selected_dates[0]
        )

        end_date = pd.Timestamp(
            selected_dates[1]
        ) + pd.Timedelta(days=1)

        filtered_df = filtered_df[
            (filtered_df["order_date"] >= start_date)
            &
            (filtered_df["order_date"] < end_date)
        ]

    return filtered_df


# ============================================================
# EXECUTIVE OVERVIEW
# ============================================================

def show_overview(df):

    st.header("📊 Executive Overview")

    st.write(
        "Key logistics delivery and cost performance indicators."
    )

    # --------------------------------------------------------
    # KPI ROW 1
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    total_orders = calculate_total_orders(df)
    delivered = calculate_total_delivered(df)
    delayed = calculate_total_delayed(df)
    on_time = calculate_on_time_percentage(df)

    col1.metric(
        "Total Orders",
        f"{total_orders:,}"
    )

    col2.metric(
        "Delivered Orders",
        f"{delivered:,}"
    )

    col3.metric(
        "Delayed Orders",
        f"{delayed:,}"
    )

    col4.metric(
        "On-Time Delivery",
        f"{on_time:.2f}%"
    )

    # --------------------------------------------------------
    # KPI ROW 2
    # --------------------------------------------------------

    col5, col6, col7, col8 = st.columns(4)

    avg_delivery = calculate_average_delivery_days(df)

    avg_delay = calculate_average_delay_days(df)

    total_cost = calculate_total_logistics_cost(df)

    avg_cost = calculate_average_logistics_cost(df)

    col5.metric(
        "Avg Delivery Days",
        f"{avg_delivery:.2f}"
    )

    col6.metric(
        "Avg Delay Days",
        f"{avg_delay:.2f}"
    )

    col7.metric(
        "Total Logistics Cost",
        f"₹{total_cost:,.2f}"
    )

    col8.metric(
        "Avg Logistics Cost",
        f"₹{avg_cost:,.2f}"
    )

    # --------------------------------------------------------
    # KPI ROW 3
    # --------------------------------------------------------

    col9, col10, col11, col12 = st.columns(4)

    avg_cost_km = calculate_average_cost_per_km(df)

    shipping_cost = calculate_total_shipping_cost(df)

    fuel_cost = calculate_total_fuel_cost(df)

    rating = calculate_average_customer_rating(df)

    col9.metric(
        "Avg Cost / KM",
        f"₹{avg_cost_km:.2f}"
    )

    col10.metric(
        "Total Shipping Cost",
        f"₹{shipping_cost:,.2f}"
    )

    col11.metric(
        "Total Fuel Cost",
        f"₹{fuel_cost:,.2f}"
    )

    col12.metric(
        "Avg Customer Rating",
        f"{rating:.2f} / 5"
    )

    st.divider()

    # --------------------------------------------------------
    # CHARTS
    # --------------------------------------------------------

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.subheader("Delivery Status")

        show_chart(plot_delivery_status, df)

    with chart_col2:

        st.subheader("Monthly Orders")

        show_chart(plot_monthly_orders, df)

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:

        st.subheader("Monthly Delivery Performance")

        show_chart(plot_monthly_delivery_performance, df)

    with chart_col4:

        st.subheader("Monthly Logistics Cost")

        show_chart(plot_cost_trend, df)


# ============================================================
# DELIVERY ANALYSIS
# ============================================================

def show_chart(plot_function, df):
    figure = plot_function(df)
    st.pyplot(figure, width="stretch")
    plt.close(figure)

def show_delivery_analysis(df):

    st.header("🚚 Delivery Analysis")

    # Delivery status

    st.subheader("Delivery Status")

    show_chart(plot_delivery_status, df)

    st.divider()

    # Monthly orders

    st.subheader("Monthly Order Trend")

    show_chart(plot_monthly_orders, df)

    st.divider()

    # Monthly performance

    st.subheader("Monthly Delivery Performance")

    show_chart(plot_monthly_delivery_performance, df)

    st.divider()

    # Delay distribution

    st.subheader("Delay Distribution")

    show_chart(plot_delay_distribution, df)

    st.divider()

    # Warehouse delay

    st.subheader("Delay by Warehouse")

    show_chart(plot_delay_by_warehouse, df)

    st.divider()

    # Shipping mode delay

    st.subheader("Delay by Shipping Mode")

    show_chart(plot_delay_by_shipping_mode, df)

    st.divider()

    # Route delay

    st.subheader("Delay by Route")

    show_chart(plot_delay_by_route, df)


# ============================================================
# ROUTE ANALYSIS
# ============================================================

def show_route_analysis(df):

    st.header("🛣️ Route Analysis")

    st.subheader("Route Delay Performance")

    show_chart(plot_delay_by_route, df)

    st.divider()

    st.subheader("Route Cost Analysis")

    show_chart(plot_cost_by_route, df)


# ============================================================
# WAREHOUSE ANALYSIS
# ============================================================

def show_warehouse_analysis(df):

    st.header("🏭 Warehouse Analysis")

    # --------------------------------------------------------
    # Orders
    # --------------------------------------------------------

    st.subheader("Orders by Warehouse")

    show_chart(plot_orders_by_warehouse, df)

    st.divider()

    # --------------------------------------------------------
    # Processing Time
    # --------------------------------------------------------

    st.subheader("Warehouse Processing Time")

    show_chart(plot_processing_time_by_warehouse, df)

    st.divider()

    # --------------------------------------------------------
    # Delays
    # --------------------------------------------------------

    st.subheader("Warehouse Delay Performance")

    show_chart(plot_delay_by_warehouse, df)


# ============================================================
# COST ANALYSIS
# ============================================================

def show_cost_analysis(df):

    st.header("💰 Cost Analysis")

    # --------------------------------------------------------
    # Shipping Mode Cost
    # --------------------------------------------------------

    st.subheader("Cost by Shipping Mode")

    show_chart(plot_cost_by_shipping_mode, df)

    st.divider()

    # --------------------------------------------------------
    # Route Cost
    # --------------------------------------------------------

    st.subheader("Cost by Route")

    show_chart(plot_cost_by_route, df)

    st.divider()

    # --------------------------------------------------------
    # Monthly Cost
    # --------------------------------------------------------

    st.subheader("Monthly Cost Trend")

    show_chart(plot_cost_trend, df)


# ============================================================
# PARTNER ANALYSIS
# ============================================================

def show_partner_analysis(df):

    st.header("📦 Delivery Partner Analysis")

    # --------------------------------------------------------
    # Shipment Volume
    # --------------------------------------------------------

    st.subheader("Shipments by Delivery Partner")

    show_chart(plot_shipments_by_partner, df)

    st.divider()

    # --------------------------------------------------------
    # Delivery Performance
    # --------------------------------------------------------

    st.subheader("Partner Delivery Performance")

    show_chart(plot_partner_delivery_performance, df)

    st.divider()

    # --------------------------------------------------------
    # Partner Cost
    # --------------------------------------------------------

    st.subheader("Partner Cost Comparison")

    show_chart(plot_partner_cost, df)

    st.divider()

    # --------------------------------------------------------
    # Customer Rating
    # --------------------------------------------------------

    st.subheader("Customer Rating Distribution")

    show_chart(plot_customer_rating_distribution, df)

    st.divider()

    st.subheader("Rating by Delivery Status")

    show_chart(plot_rating_by_delivery_status, df)


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():

    # --------------------------------------------------------
    # TITLE
    # --------------------------------------------------------

    st.title(
        "🚚 Logistics Delivery Performance & Cost Analytics"
    )

    st.markdown(
        """
        **Data Analytics & Business Analytics Dashboard**

        Analyze delivery performance, logistics costs, routes,
        warehouses, shipping modes, and delivery partners.
        """
    )

    st.divider()

    # --------------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------------

    df = load_dashboard_data()

    # --------------------------------------------------------
    # SIDEBAR FILTERS
    # --------------------------------------------------------

    filtered_df = show_sidebar_filters(df)

    # --------------------------------------------------------
    # FILTER SUMMARY
    # --------------------------------------------------------

    st.sidebar.divider()

    st.sidebar.info(
        f"Showing {len(filtered_df):,} of {len(df):,} records"
    )

    # --------------------------------------------------------
    # EMPTY DATA CHECK
    # --------------------------------------------------------

    if filtered_df.empty:

        st.warning(
            "⚠️ No records found for the selected filters."
        )

        st.stop()

    # --------------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------------

    page = st.sidebar.radio(
        "📌 Select Analysis",
        [
            "Executive Overview",
            "Delivery Analysis",
            "Route Analysis",
            "Warehouse Analysis",
            "Cost Analysis",
            "Partner Analysis"
        ]
    )

    # --------------------------------------------------------
    # PAGE ROUTING
    # --------------------------------------------------------

    if page == "Executive Overview":

        show_overview(filtered_df)

    elif page == "Delivery Analysis":

        show_delivery_analysis(filtered_df)

    elif page == "Route Analysis":

        show_route_analysis(filtered_df)

    elif page == "Warehouse Analysis":

        show_warehouse_analysis(filtered_df)

    elif page == "Cost Analysis":

        show_cost_analysis(filtered_df)

    elif page == "Partner Analysis":

        show_partner_analysis(filtered_df)

    # --------------------------------------------------------
    # FOOTER
    # --------------------------------------------------------

    st.divider()

    st.caption(
        "Logistics Delivery Performance & Cost Analytics | "
        "Python • Pandas • Seaborn • Streamlit"
    )


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":
    main()