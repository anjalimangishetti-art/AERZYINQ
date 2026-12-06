
import streamlit as st
import pandas as pd
import pydeck as pdk

from opensky_api import get_flights

st.set_page_config(
    page_title="AERZYNQ | Live Tracking",
    page_icon="✈️",
    layout="wide"
)

# Midnight Purple + Neon Pink Theme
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

st.title("✈️ AERZYNQ - Live Flight Tracking")
st.caption("Aircraft Position Monitoring | OpenSky Network")

# Refresh button
if st.button("🔄 Refresh Aircraft Data"):
    st.cache_data.clear()

@st.cache_data(ttl=60)
def load_flights():
    return get_flights()

try:
    data = load_flights()
    states = data.get("states") or []

    flights = []

    for aircraft in states:
        if aircraft[5] is not None and aircraft[6] is not None:

            flights.append({
                "Callsign": (aircraft[1] or "Unknown").strip(),
                "Country": aircraft[2] or "Unknown",
                "Longitude": aircraft[5],
                "Latitude": aircraft[6],
                "Altitude (m)": aircraft[7],
                "On Ground": aircraft[8],
                "Speed (km/h)": (
                    round(aircraft[9] * 3.6, 2)
                    if aircraft[9] is not None else None
                )
            })

    df = pd.DataFrame(flights)

    if not df.empty:

        # Summary metrics
        airborne = int((df["On Ground"] == False).sum())
        ground = int((df["On Ground"] == True).sum())

        avg_speed = df["Speed (km/h)"].mean()

        st.subheader("📊 Aircraft Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Aircraft Tracked", len(df))
        col2.metric("In Air", airborne)
        col3.metric("On Ground", ground)
        col4.metric(
            "Average Speed",
            f"{avg_speed:.1f} km/h"
            if pd.notna(avg_speed) else "N/A"
        )

        st.divider()

        # Search and filters
        st.subheader("🔍 Search Aircraft")

        col1, col2 = st.columns(2)

        with col1:
            search_callsign = st.text_input(
                "Search by Callsign",
                placeholder="Enter aircraft callsign"
            )

        with col2:
            countries = [
                "All Countries"
            ] + sorted(df["Country"].dropna().unique().tolist())

            selected_country = st.selectbox(
                "Filter by Country",
                countries
            )

        filtered_df = df.copy()

        if search_callsign:
            filtered_df = filtered_df[
                filtered_df["Callsign"].str.contains(
                    search_callsign,
                    case=False,
                    na=False
                )
            ]

        if selected_country != "All Countries":
            filtered_df = filtered_df[
                filtered_df["Country"] == selected_country
            ]

        st.metric("Matching Aircraft", len(filtered_df))

        # Aircraft map
        st.subheader("🗺️ Live Aircraft Location Map")

        if not filtered_df.empty:

            st.pydeck_chart(
                pdk.Deck(
                    map_style=None,
                    initial_view_state=pdk.ViewState(
                        latitude=filtered_df["Latitude"].mean(),
                        longitude=filtered_df["Longitude"].mean(),
                        zoom=3,
                        pitch=0
                    ),
                    layers=[
                        pdk.Layer(
                            "ScatterplotLayer",
                            data=filtered_df,
                            get_position="[Longitude, Latitude]",
                            get_radius=5000,
                            get_fill_color=[255, 54, 201],
                            pickable=True
                        )
                    ],
                    tooltip={
                        "text": (
                            "Callsign: {Callsign}\n"
                            "Country: {Country}\n"
                            "Altitude: {Altitude (m)} m\n"
                            "Speed: {Speed (km/h)} km/h"
                        )
                    }
                ),
                use_container_width=True
            )

        else:
            st.info("No aircraft match your search.")

        # Aircraft information
        st.subheader("✈️ Aircraft Information")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        # Download filtered information
        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Aircraft Data",
            data=csv,
            file_name="aerzynq_aircraft_data.csv",
            mime="text/csv"
        )

    else:
        st.warning(
            "No aircraft with available position information were returned."
        )

    st.caption(
        "Source: OpenSky Network API. Positions and aircraft details "
        "depend on available transponder data and API coverage. "
        "This is not a commercial flight schedule."
    )

except Exception as error:
    st.error(f"Could not load aircraft data: {error}")
    st.info("Check your OpenSky connection and try again.")
