
"""
fetch_data.py - Week 8: get weather data from an API
and save it as DATA/raw.csv.

Run it: python fetch_data.py
"""
# imports the necessary modules
from pathlib import Path

import pandas as pd
import requests

# ---- Settings ---------------------------------------------------------------
# URL and parameters for the API request 
URL = "https://api.open-meteo.com/v1/forecast"

PARAMS = {
    "latitude": 25.2048,
    "longitude": 55.2708,
    "hourly": [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m",
        "weather_code"
    ],
    "forecast_days": 7,
    "timezone": "Asia/Dubai"
}

RECORDS_KEY = "hourly"

RENAME = {
    "time": "date",
    "temperature_2m": "temperature",
    "relative_humidity_2m": "humidity",
    "wind_speed_10m": "wind_speed"
}

KEEP = [
    "date",
    "temperature",
    "humidity",
    "precipitation",
    "wind_speed",
    "weather_code"
]

MUST_HAVE = ["temperature"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# ---- The functions ----------------------------------------------------------


def get_data(url, params):
    """Ask the API for weather data."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the API response into a pandas table."""
    records = data[records_key]

    return pd.DataFrame(records)


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)

    df = df[KEEP]

    df = df.dropna(subset=MUST_HAVE)

    return df


def save_data(df, path):
    """Save the weather data as a CSV file."""
    path.parent.mkdir(exist_ok=True)

    df.to_csv(path, index=False)

    print(f"Saved {len(df)} rows to {path}")


# ---- Main program -----------------------------------------------------------

if __name__ == "__main__":

    data = get_data(URL, PARAMS)

    if data is not None:
        table = make_table(data, RECORDS_KEY)

        table = tidy_data(table)

        print(table.head())

        save_data(table, RAW_FILE)
