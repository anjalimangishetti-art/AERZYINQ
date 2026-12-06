
import streamlit as st
import pandas as pd
from pathlib import Path

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="AERZYNQ",
    page_icon="✈️",
    layout="wide"
)

# ----------------------------------
# PROJECT PATHS
# ----------------------------------

BASE_DIR = Path(__file__).parent
BANNER_PATH = BASE_DIR / "assets" / "aerzynq_banner.png"

# ----------------------------------
# THEME
# ----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #100D24;
    color: #F7F2FF;
}

[data-testid="stSidebar"] {
    background-color: #17112B;
}

h1, h2, h3 {
    color: #FF36C9 !important;
}

.stMetric {
    background-color: #241039;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #713B91;
}

.stMetric label {
    color: #B76AFF !important;
}

.stMetric [data-testid="stMetricValue"] {
    color: #FF36C9;
}

div.stButton > button {
    background-color: #FF36C9;
    color: white;
    border-radius: 8px;
    border: none;
}

div.stButton > button:hover {
    background-color: #B76AFF;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.title("✈️ AERZYNQ")
st.sidebar.caption("SMART FLIGHTS. SMARTER INSIGHTS.")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Flight Search"
    ]
)

# ----------------------------------
# HOME PAGE
# ----------------------------------

if page == "Home":

    # BANNER
    if BANNER_PATH.is_file():
        try:
            st.image(
                str(BANNER_PATH),
                use_container_width=True
            )
        except Exception:
            st.warning("Banner could not be displayed.")
    else:
        st.warning(
            "Banner not found. Check assets/aerzynq_banner.png"
        )

    st.title("Welcome to AERZYNQ")

    st.subheader(
        "Intelligent Airline Management Platform"
    )

    st.write(
        "AERZYNQ is an intelligent airline management platform "
        "that helps users explore flight information, track aircraft, "
        "analyse airline performance and predict possible flight delays "
        "using machine learning."
    )

    st.markdown("---")

    # DASHBOARD METRICS

    st.subheader("Platform Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Flights", "1,250")
    col2.metric("Passengers", "85,400")
    col3.metric("Delayed Flights", "120")

    st.caption(
        "Note: These figures are demonstration values, "
        "not live airline statistics."
    )

    st.markdown("---")

    # PROJECT FEATURES

    st.subheader("Explore AERZYNQ")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍 Flight Search")
        st.write(
            "Explore flight information using origin "
            "and destination filters."
        )

    with col2:
        st.markdown("### 🌍 Live Flight Tracking")
        st.write(
            "Monitor available aircraft positions "
            "using OpenSky Network data."
        )

    with col3:
        st.markdown("### 📊 Flight Analytics")
        st.write(
            "Explore aircraft statistics, speed "
            "and altitude distributions."
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown("### 🤖 AI Delay Prediction")
        st.write(
            "Explore machine-learning-based flight "
            "delay predictions."
        )

    with col5:
        st.markdown("### 🏆 Airline Performance")
        st.write(
            "Compare airline performance and "
            "on-time statistics."
        )

    with col6:
        st.markdown("### 📈 Model Performance")
        st.write(
            "Understand model accuracy and "
            "prediction evaluation."
        )

    st.markdown("---")

    st.subheader("Our Mission")

    st.write(
        "To make airline information easier to understand "
        "through data analytics, real-time aircraft tracking "
        "and machine learning."
    )

    st.markdown("---")

    st.caption(
        "© 2026 AERZYNQ | SMART FLIGHTS. SMARTER INSIGHTS."
    )

# ----------------------------------
# FLIGHT SEARCH PAGE
# ----------------------------------

elif page == "Flight Search":

    st.title("✈️ Flight Search")

    st.write(
        "Search and explore sample airline flight information."
    )

    flight_data = pd.DataFrame({
        "Flight": [
            "AI101", "6E202", "UK303",
            "SG404", "AI505", "6E606"
        ],
        "Airline": [
            "Air India", "IndiGo", "Vistara",
            "SpiceJet", "Air India", "IndiGo"
        ],
        "Origin": [
            "Delhi", "Mumbai", "Bangalore",
            "Hyderabad", "Chennai", "Delhi"
        ],
        "Destination": [
            "Mumbai", "Delhi", "Hyderabad",
            "Bangalore", "Kolkata", "Chennai"
        ],
        "Status": [
            "On Time", "Delayed", "On Time",
            "On Time", "Delayed", "On Time"
        ]
    })

    col1, col2 = st.columns(2)

    with col1:
        origin = st.selectbox(
            "Select Origin",
            ["All"] + sorted(
                flight_data["Origin"].unique().tolist()
            )
        )

    with col2:
        destination = st.selectbox(
            "Select Destination",
            ["All"] + sorted(
                flight_data["Destination"].unique().tolist()
            )
        )

    filtered_data = flight_data.copy()

    if origin != "All":
        filtered_data = filtered_data[
            filtered_data["Origin"] == origin
        ]

    if destination != "All":
        filtered_data = filtered_data[
            filtered_data["Destination"] == destination
        ]

    st.subheader("Available Flights")

    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Note: This is sample flight-search data, "
        "not a live commercial flight schedule."
    )
