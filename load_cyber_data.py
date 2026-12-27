
"""
load_cyber_data.py - Load Cyber Security data into its database.
"""

from pathlib import Path

from app_model.db import connect_database
from app_model.records import load_csv, count_records

DATA_FOLDER = Path(__file__).parent / "DATA"


if __name__ == "__main__":
    conn = connect_database("cyber")

    csv_file = DATA_FOLDER / "cyber_security.csv"

    if csv_file.exists():
        load_csv(conn, csv_file)
        print(f"Loaded {count_records(conn)} Cyber Security records.")
    else:
        print("Cyber Security CSV file not found.")

    conn.close()
