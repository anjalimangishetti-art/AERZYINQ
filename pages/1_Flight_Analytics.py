
import streamlit as st
import pandas as pd
import plotly.express as px
from opensky_api import get_flights

st.set_page_config(
    page_title="AERZYNQ - Flight Analytics",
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

st.title("📊 AERZYNQ Flight Analytics")
st.caption("Live Aircraft Insights | OpenSky Network")

# Refresh aircraft data
if st.button("🔄 Refresh Aircraft Data"):
    st.cache_data.clear()

@st.cache_data(ttl=60)
def load_aircraft():
    return get_flights()

try:
    data = load_aircraft()
    states = data.get("states") or []

    aircraft_list = []

    for aircraft in states:
        aircraft_list.append({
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

    df = pd.DataFrame(aircraft_list)

    if not df.empty:

        # Summary metrics
        airborne = int((df["On Ground"] == False).sum())
        on_ground = int((df["On Ground"] == True).sum())

        avg_speed = df["Speed (km/h)"].mean()
        avg_altitude = df["Altitude (m)"].mean()

        st.subheader("✈️ Aircraft Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Aircraft", len(df))
        col2.metric("Aircraft in Air", airborne)
        col3.metric("Aircraft on Ground", on_ground)
        col4.metric(
            "Average Speed",
            f"{avg_speed:.1f} km/h" if pd.notna(avg_speed) else "N/A"
        )

        st.divider()

        # Country filter
        st.subheader("🌍 Country Analysis")

        countries = ["All Countries"] + sorted(
            df["Country"].dropna().unique().tolist()
        )

        selected_country = st.selectbox(
            "Select Country",
            countries
        )

        if selected_country == "All Countries":
            filtered_df = df.copy()
        else:
            filtered_df = df[
                df["Country"] == selected_country
            ].copy()

        st.metric("Aircraft in Selected View", len(filtered_df))

        # Top 10 countries chart
        country_data = (
            df["Country"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        country_data.columns = ["Country", "Aircraft"]

        fig_country = px.bar(
            country_data,
            x="Country",
            y="Aircraft",
            color="Aircraft",
            title="Top 10 Countries by Aircraft Count",
            color_continuous_scale=["#B76AFF", "#FF36C9"]
        )

        fig_country.update_layout(
            paper_bgcolor="#100D24",
            plot_bgcolor="#100D24",
            font_color="#F7F2FF"
        )

        st.plotly_chart(fig_country, use_container_width=True)

        # Aircraft status chart
        st.subheader("🛫 Aircraft Status")

        status_df = pd.DataFrame({
            "Status": ["In Air", "On Ground"],
            "Aircraft": [airborne, on_ground]
        })

        fig_status = px.pie(
            status_df,
            names="Status",
            values="Aircraft",
            hole=0.55,
            color_discrete_sequence=["#FF36C9", "#B76AFF"],
            title="Aircraft in Air vs On Ground"
        )

        fig_status.update_layout(
            paper_bgcolor="#100D24",
            font_color="#F7F2FF"
        )

        st.plotly_chart(fig_status, use_container_width=True)

        # Speed analysis
        st.subheader("⚡ Aircraft Speed Analysis")

        speed_df = filtered_df.dropna(
            subset=["Speed (km/h)"]
        )

        if not speed_df.empty:
            fig_speed = px.histogram(
                speed_df,
                x="Speed (km/h)",
                nbins=30,
                title="Aircraft Speed Distribution",
                color_discrete_sequence=["#FF36C9"]
            )

            fig_speed.update_layout(
                paper_bgcolor="#100D24",
                plot_bgcolor="#100D24",
                font_color="#F7F2FF"
            )

            st.plotly_chart(fig_speed, use_container_width=True)
        else:
            st.info("No speed information available.")

        # Altitude analysis
        st.subheader("📈 Aircraft Altitude Analysis")

        altitude_df = filtered_df.dropna(
            subset=["Altitude (m)"]
        )

        if not altitude_df.empty:
            fig_altitude = px.histogram(
                altitude_df,
                x="Altitude (m)",
                nbins=30,
                title="Aircraft Altitude Distribution",
                color_discrete_sequence=["#B76AFF"]
            )

            fig_altitude.update_layout(
                paper_bgcolor="#100D24",
                plot_bgcolor="#100D24",
                font_color="#F7F2FF"
            )

            st.plotly_chart(
                fig_altitude,
                use_container_width=True
            )
        else:
            st.info("No altitude information available.")

        # Aircraft location map
        st.subheader("🗺️ Aircraft Location Map")

        map_data = filtered_df.dropna(
            subset=["Latitude", "Longitude"]
        )

        if not map_data.empty:
            st.map(
                map_data,
                latitude="Latitude",
                longitude="Longitude"
            )
        else:
            st.info("No aircraft position data available.")

        # Aircraft details
        st.subheader("✈️ Aircraft Information")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

    else:
        st.warning("OpenSky did not return aircraft data.")

    st.caption(
        "Source: OpenSky Network API. Aircraft data is subject "
        "to API coverage and availability. This is not a commercial "
        "flight schedule or delay database."
    )

except Exception as error:
    st.error(f"Unable to load aircraft data: {error}")
    st.info("Please check your OpenSky connection and try again.")
