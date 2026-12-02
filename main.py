import pandas as pd
import numpy as np
import requests
import sqlite3

from src.config import API_KEY, DEFAULT_SPORT, DEFAULT_REGION, DEFAULT_MARKET


def main():
    """Verify that the project environment is configured."""

    print("Sports Arbitrage Detection System")
    print("-" * 40)

    # Display installed library versions
    print("Pandas version:", pd.__version__)
    print("NumPy version:", np.__version__)
    print("Requests version:", requests.__version__)
    print("SQLite version:", sqlite3.sqlite_version)
    print("Default sport:", DEFAULT_SPORT)
    print("Default region:", DEFAULT_REGION)
    print("Default market:", DEFAULT_MARKET)

    # Verify that the API key is loaded
    if API_KEY:
        print("API key loaded successfully.")
    else:
        print("Error: API key not found.")


if __name__ == "__main__":
    main()