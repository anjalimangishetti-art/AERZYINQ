
import streamlit as st

st.set_page_config(
    page_title="AERZYNQ | Project Overview",
    page_icon="🚀",
    layout="wide"
)

# Theme
st.markdown("""
<style>
.stApp {
    background-color: #100D24;
    color: #F7F2FF;
}
h1, h2, h3 {
    color: #FF36C9 !important;
}
.info-card {
    background-color: #241039;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# Heading
st.title("🚀 AERZYNQ")
st.subheader("Intelligent Airline Management & Flight Analytics Platform")

st.markdown(
    "**SMART FLIGHTS. SMARTER INSIGHTS.**"
)

st.divider()

# Introduction
st.header("🌍 1. Project Introduction")

st.write("""
AERZYNQ is a Python-based airline management and flight analytics
platform designed to display aircraft positions, analyse flight
information and demonstrate AI-based flight delay prediction.

It combines data analysis, visualisation, live aircraft tracking
and machine learning in one interactive website.
""")

# Problem statement
st.header("⚠️ 2. Problem Statement")

st.write("""
Airline and aviation information can be spread across different
platforms. It can be difficult for users to understand aircraft
positions, flight patterns and possible delay risks in one place.

AERZYNQ demonstrates how data and technology can help organise
and understand aviation information.
""")

# Objectives
st.header("🎯 3. Project Objectives")

objectives = [
    "Display aircraft positions using OpenSky Network data.",
    "Present flight analytics through interactive charts.",
    "Demonstrate machine learning-based delay prediction.",
    "Compare sample airline performance.",
    "Provide an easy-to-use aviation dashboard."
]

for item in objectives:
    st.markdown(f"- {item}")

# Modules
st.header("🧩 4. Main Project Modules")

modules = {
    "Home": "Main dashboard and project introduction.",
    "Flight Search": "Search available flight information in the current dataset.",
    "Flight Analytics": "Explore aircraft data, countries, speed and altitude.",
    "AI Delay Prediction": "Estimate delay probability using a trained ML model.",
    "Live Flight Tracking": "Display aircraft positions received from OpenSky.",
    "Airline Performance": "Compare demonstration airline performance.",
    "Model Performance": "Evaluate the machine learning model.",
    "Project Overview": "Explain the project, objectives and technology."
}

for name, description in modules.items():
    st.markdown(
        f'<div class="info-card"><b>{name}</b><br>{description}</div>',
        unsafe_allow_html=True
    )

# Technology stack
st.header("💻 5. Technology Stack")

tech = [
    "Python - Main programming language",
    "Streamlit - Website and dashboard",
    "Pandas - Data processing",
    "Plotly - Interactive charts",
    "PyDeck - Aircraft location map",
    "Scikit-learn - Machine learning",
    "OpenSky Network API - Aircraft tracking data",
    "VS Code - Development environment"
]

for item in tech:
    st.markdown(f"- {item}")

# System workflow
st.header("🔄 6. System Workflow")

st.code("""
OpenSky Network API
        |
        v
Python Data Collection
        |
        v
Data Processing with Pandas
        |
        v
AERZYNQ Streamlit Dashboard
        |
        +------> Live Aircraft Map
        |
        +------> Flight Analytics
        |
        +------> AI Delay Prediction
        |
        +------> Airline Performance
""", language="text")

# Future scope
st.header("🔮 7. Future Scope")

future = [
    "Integrate reliable commercial flight schedule data.",
    "Add more detailed flight search and status information.",
    "Improve the AI model using suitable real-world labelled data.",
    "Add airport-level analytics.",
    "Develop user accounts and personalised dashboards.",
    "Deploy the platform online."
]

for item in future:
    st.markdown(f"- {item}")

# Limitations
st.header("📌 8. Project Limitations")

st.write("""
- OpenSky coverage depends on aircraft transponder data.
- OpenSky positions do not provide a complete commercial flight schedule.
- The delay prediction model uses synthetic practice data.
- Airline performance figures are demonstration data.
- AI predictions are experimental and are not guaranteed flight outcomes.
""")

st.divider()

st.success("AERZYNQ — SMART FLIGHTS. SMARTER INSIGHTS.")

st.caption(
    "Academic project | Developed using Python, Data Analytics and Machine Learning"
)
