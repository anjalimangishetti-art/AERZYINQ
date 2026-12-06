
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AERZYNQ - Airline Performance",
    page_icon="🏆",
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
[data-testid="stMetric"] {
    background-color: #241039;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏆 AERZYNQ - Airline Performance")
st.caption("Airline comparison and performance dashboard")

# Demonstration dataset
data = pd.DataFrame({
    "Airline": ["Air India", "IndiGo", "Vistara", "SpiceJet"],
    "Total Flights": [320, 450, 180, 250],
    "On-Time Flights": [270, 390, 150, 190],
    "Delayed Flights": [40, 45, 20, 45]
})

data["Cancelled Flights"] = (
    data["Total Flights"]
    - data["On-Time Flights"]
    - data["Delayed Flights"]
)

data["On-Time Rate"] = (
    data["On-Time Flights"] / data["Total Flights"] * 100
).round(1)

data["Delay Rate"] = (
    data["Delayed Flights"] / data["Total Flights"] * 100
).round(1)

data["Cancellation Rate"] = (
    data["Cancelled Flights"] / data["Total Flights"] * 100
).round(1)

# Filters
st.subheader("🔍 Airline Filter")

selected_airlines = st.multiselect(
    "Select airlines to compare",
    data["Airline"].tolist(),
    default=data["Airline"].tolist()
)

filtered_data = data[
    data["Airline"].isin(selected_airlines)
]

if not filtered_data.empty:

    # Metrics
    st.subheader("📊 Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Airlines", len(filtered_data))
    col2.metric(
        "Total Flights",
        int(filtered_data["Total Flights"].sum())
    )
    col3.metric(
        "On-Time Flights",
        int(filtered_data["On-Time Flights"].sum())
    )
    col4.metric(
        "Delayed Flights",
        int(filtered_data["Delayed Flights"].sum())
    )

    st.divider()

    # On-time comparison
    st.subheader("⏱️ On-Time Performance")

    fig1 = px.bar(
        filtered_data,
        x="Airline",
        y="On-Time Rate",
        text="On-Time Rate",
        color="Airline",
        title="On-Time Rate by Airline (%)"
    )

    fig1.update_layout(
        yaxis_range=[0, 100],
        plot_bgcolor="#100D24",
        paper_bgcolor="#100D24",
        font_color="#F7F2FF"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Delay comparison
    st.subheader("⚠️ Flight Delay Comparison")

    fig2 = px.bar(
        filtered_data,
        x="Airline",
        y="Delayed Flights",
        color="Airline",
        text="Delayed Flights",
        title="Number of Delayed Flights"
    )

    fig2.update_layout(
        plot_bgcolor="#100D24",
        paper_bgcolor="#100D24",
        font_color="#F7F2FF"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Flight status distribution
    st.subheader("🛫 Flight Status Distribution")

    status_data = filtered_data.melt(
        id_vars="Airline",
        value_vars=[
            "On-Time Flights",
            "Delayed Flights",
            "Cancelled Flights"
        ],
        var_name="Flight Status",
        value_name="Number of Flights"
    )

    fig3 = px.bar(
        status_data,
        x="Airline",
        y="Number of Flights",
        color="Flight Status",
        barmode="group",
        title="On-Time vs Delayed vs Cancelled"
    )

    fig3.update_layout(
        plot_bgcolor="#100D24",
        paper_bgcolor="#100D24",
        font_color="#F7F2FF"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Performance table
    st.subheader("📋 Detailed Airline Comparison")

    st.dataframe(
        filtered_data,
        hide_index=True,
        use_container_width=True
    )

    # Best on-time rate
    best_airline = filtered_data.loc[
        filtered_data["On-Time Rate"].idxmax()
    ]

    st.success(
        f"Highest on-time rate in this sample: "
        f"{best_airline['Airline']} "
        f"({best_airline['On-Time Rate']}%)"
    )

else:
    st.info("Select at least one airline to view performance.")

st.caption(
    "Note: Demonstration data only. These figures are not actual "
    "airline performance records."
)
