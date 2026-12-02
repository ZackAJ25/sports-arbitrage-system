import os
from pathlib import Path
from dotenv import load_dotenv

# Locate the project's root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from the .env file
load_dotenv(BASE_DIR / ".env")

# Retrieve the API key securely
API_KEY = os.getenv("ODDS_API_KEY")

# Base URL for The Odds API
BASE_URL = "https://api.the-odds-api.com/v4"

# Default settings for initial development
DEFAULT_SPORT = "basketball_nba"
DEFAULT_REGION = "us"
DEFAULT_MARKET = "h2h"