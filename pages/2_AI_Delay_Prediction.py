
import streamlit as st
import pandas as pd
import joblib

from pathlib import Path

st.set_page_config(
    page_title="AERZYNQ | AI Delay Prediction",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #100D24;
    color: #F7F2FF;
}
h1, h2, h3 {
    color: #FF36C9 !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 AERZYNQ - AI Flight Delay Prediction")
st.caption("Machine Learning Model | Practice Dataset")

# Load trained model and dataset
BASE_DIR = Path(__file__).resolve().parent.parent
model_path = BASE_DIR / "delay_model.pkl"
data_path = BASE_DIR / "data" / "flight_delays.csv"

try:
    model = joblib.load(model_path)
    df = pd.read_csv(data_path)

    st.write("Enter the flight details below.")

    col1, col2 = st.columns(2)

    with col1:
        carrier = st.selectbox(
            "Airline Code",
            sorted(df["carrier"].dropna().unique())
        )
        origin = st.selectbox(
            "Departure Airport",
            sorted(df["origin"].dropna().unique())
        )
        sched_dep_hour = st.slider(
            "Scheduled Departure Hour",
            0, 23, 12
        )

    with col2:
        dest = st.selectbox(
            "Destination Airport",
            sorted(df["dest"].dropna().unique())
        )
        distance_mi = st.number_input(
            "Flight Distance (miles)",
            min_value=1,
            max_value=6000,
            value=500
        )

    col3, col4 = st.columns(2)

    with col3:
        month = st.selectbox(
            "Month",
            list(range(1, 13))
        )

    with col4:
        day_of_week = st.selectbox(
            "Day of Week (Monday = 0)",
            list(range(7))
        )

    if st.button("Predict Flight Delay"):
        if origin == dest:
            st.warning("Departure and destination must be different.")
        else:
            flight = pd.DataFrame([{
                "carrier": carrier,
                "origin": origin,
                "dest": dest,
                "sched_dep_hour": sched_dep_hour,
                "distance_mi": distance_mi,
                "month": month,
                "day_of_week": day_of_week
            }])

            prediction = model.predict(flight)[0]
            probability = model.predict_proba(flight)[0][1]

            st.subheader("Prediction Result")

            st.metric(
                "Estimated Delay Probability",
                f"{probability * 100:.2f}%"
            )

            if prediction == 1:
                st.error("The model predicts a possible arrival delay of 15 minutes or more.")
            else:
                st.success("The model predicts an arrival delay under 15 minutes.")

            st.caption(
                "Educational demonstration using a synthetic dataset. "
                "This is not a real-world flight prediction."
            )

except FileNotFoundError:
    st.error("Model or dataset file not found. Check your project folders.")
except Exception as error:
    st.error(f"Prediction error: {error}")
