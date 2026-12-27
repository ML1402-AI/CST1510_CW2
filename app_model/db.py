
"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path

DATA_FOLDER = Path(__file__).parent.parent / "DATA"


def connect_database(subject="ai"):
    """Open the database file and return the connection."""

    databases = {
        "ai": DATA_FOLDER / "ai_data.db",
        "cyber": DATA_FOLDER / "cyber_data.db",
        "IT": DATA_FOLDER / "it_data.db",
    }

    # If a custom database path is provided, use it.
    if isinstance(subject, (str, Path)) and subject not in databases:
        path = Path(subject)
    else:
        if subject not in databases:
            raise ValueError(f"Unknown subject: {subject}")
        path = databases[subject]

    path.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(path)
