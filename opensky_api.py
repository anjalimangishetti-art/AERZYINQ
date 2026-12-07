
import requests
import json
import time
import logging
import os
from datetime import datetime, timedelta

try:
    import streamlit as st
    CLIENT_ID = st.secrets["OPENSKY_CLIENT_ID"]
    CLIENT_SECRET = st.secrets["OPENSKY_CLIENT_SECRET"]
except Exception:
    CLIENT_ID = os.getenv("OPENSKY_CLIENT_ID", "")
    CLIENT_SECRET = os.getenv("OPENSKY_CLIENT_SECRET", "")
if credentials_path.exists():
    with open(credentials_path, "r") as file:
        credentials = json.load(file)
        CLIENT_ID = credentials.get("clientId", "")
        CLIENT_SECRET = credentials.get("clientSecret", "")

TOKEN_URL = "https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token"

def get_access_token():
    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()["access_token"]


def get_flights():
    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    url = "https://opensky-network.org/api/states/all"

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    try:
        data = get_flights()

        print("OpenSky connection successful!")

        if data.get("states"):
            print("Aircraft found:", len(data["states"]))
            print("First aircraft:", data["states"][0])
        else:
            print("No aircraft data returned.")

    except Exception as error:
        print("Connection failed:", error)

