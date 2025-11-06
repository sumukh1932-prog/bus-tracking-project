# app.py
import streamlit as st
import pandas as pd
import requests
import time
import pydeck as pdk

st.set_page_config(
    page_title="Mumbai Bus Tracker",
    page_icon="🚌",
    layout="wide"
)

st.title(" Mumbai Real-Time Bus Tracker")
st.markdown("### Live map and passenger statistics for Mumbai local buses")

placeholder = st.empty()

# Mumbai center coordinates
MUMBAI_CENTER = [19.0760, 72.8777]

while True:
    try:
        # Fetch live bus data
        response = requests.get("http://127.0.0.1:5000/get_buses")
        buses = response.json()

        if not buses:
            st.warning("No bus data received yet. Waiting for simulator...")
            time.sleep(2)
            continue

        # Convert to DataFrame
        df = pd.DataFrame([
            {"Bus Name": name, "Latitude": data["lat"], "Longitude": data["lon"], "Passengers": data["passengers"]}
            for name, data in buses.items()
        ])

        # Create map layer
        layer = pdk.Layer(
            "ScatterplotLayer",
            data=df,
            get_position='[Longitude, Latitude]',
            get_fill_color='[255, 0, 0, 180]',
            get_radius=100,
            pickable=True
        )

        view_state = pdk.ViewState(
            latitude=MUMBAI_CENTER[0],
            longitude=MUMBAI_CENTER[1],
            zoom=11,
            pitch=0
        )

        # Render map + data in same spot
        with placeholder.container():
            st.subheader("📍 Live Bus Map (Mumbai)")
            st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state))

            st.subheader("Current Bus Status")
            st.dataframe(df.style.format(precision=5), use_container_width=True)

    except Exception as e:
        st.error(f"Error fetching data: {e}")

    time.sleep(3)
