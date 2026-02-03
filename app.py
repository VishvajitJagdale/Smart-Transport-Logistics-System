import streamlit as st
import pandas as pd

from route_optimizer import get_optimized_route
from traffic_analysis import traffic_factor
from cost_calculator import calculate_cost
from time_estimator import estimate_time
from load_manager import check_load
from savings_engine import calculate_savings
from infrastructure import infrastructure_suggestions

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Smart Transport & Logistics System",
    page_icon="🚚",
    layout="centered"
)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("🚚 Smart Transport & Logistics Optimization System")
st.caption("Cost-efficient logistics planning using smart algorithms & existing infrastructure")

st.divider()

# -------------------------------------------------
# INPUT SECTION
# -------------------------------------------------
st.subheader("📥 Input Parameters")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Source Location",
        ["Warehouse", "CityA", "CityB"]
    )
    vehicle = st.selectbox(
        "Vehicle Type",
        ["Mini Truck", "Medium Truck", "Heavy Truck"]
    )
    load = st.number_input(
        "Cargo Load (tons)",
        min_value=0.5,
        max_value=10.0,
        step=0.5
    )

with col2:
    destination = st.selectbox(
        "Destination Location",
        ["CityB", "CityC", "Destination"]
    )
    traffic = st.selectbox(
        "Traffic Level",
        ["Low", "Medium", "High"]
    )

st.divider()

# -------------------------------------------------
# BUTTON ACTION
# -------------------------------------------------
if st.button("🚀 Optimize Transport Plan"):

    # ---------------- Load Check ----------------
    load_ok, capacity = check_load(vehicle, load)

    if not load_ok:
        st.error(
            f"❌ Load exceeds vehicle capacity!\n\n"
            f"Selected Vehicle Capacity: {capacity} tons"
        )
    else:
        st.success("✅ Vehicle capacity is suitable for the cargo")

        # ---------------- Route Optimization ----------------
        tf = traffic_factor(traffic)
        path, distance = get_optimized_route(source, destination, tf)

        # ---------------- Cost Calculation ----------------
        fuel, driver, maint, toll, optimized_cost = calculate_cost(distance, vehicle)

        # Assume traditional cost (no optimization)
        normal_cost = optimized_cost * 1.25
        saved_amount, saved_percent = calculate_savings(normal_cost, optimized_cost)

        # ---------------- Time Estimation ----------------
        delivery_time = estimate_time(distance, traffic)

        # -------------------------------------------------
        # DASHBOARD OUTPUT
        # -------------------------------------------------
        st.divider()
        st.subheader("📊 Optimization Results")

        colA, colB, colC = st.columns(3)

        colA.metric("💰 Total Cost", f"₹ {optimized_cost}", f"-₹ {saved_amount}")
        colB.metric("⏱️ Delivery Time", f"{delivery_time} hrs")
        colC.metric("📦 Vehicle Load", f"{load} / {capacity} tons")

        # -------------------------------------------------
        # TABS
        # -------------------------------------------------
        tab1, tab2, tab3, tab4 = st.tabs(
            ["🛣️ Route", "💸 Cost Breakdown", "📈 Savings", "🏗️ Infrastructure"]
        )

        # ---------------- Route Tab ----------------
        with tab1:
            st.subheader("Optimized Route")
            st.write(" → ".join(path))
            st.info(f"Total Distance: {round(distance, 2)} km")

        # ---------------- Cost Tab ----------------
        with tab2:
            df_cost = pd.DataFrame({
                "Cost Component": ["Fuel", "Driver", "Maintenance", "Toll"],
                "Cost (₹)": [fuel, driver, maint, toll]
            })
            st.table(df_cost)

        # ---------------- Savings Tab ----------------
        with tab3:
            st.success("Cost Optimization Summary")
            st.write(f"Traditional Cost: ₹ {round(normal_cost,2)}")
            st.write(f"Optimized Cost: ₹ {optimized_cost}")
            st.write(f"💰 Savings: ₹ {saved_amount} ({saved_percent}%)")

        # ---------------- Infrastructure Tab ----------------
        with tab4:
            st.warning("Low-Cost Infrastructure Suggestions")
            for suggestion in infrastructure_suggestions(distance):
                st.write("✔", suggestion)

        # -------------------------------------------------
        # FOOTER MESSAGE
        # -------------------------------------------------
        st.divider()
        st.caption(
            "✔ This system improves logistics efficiency using smart planning "
            "instead of expensive infrastructure expansion."
        )
