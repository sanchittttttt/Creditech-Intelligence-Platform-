# Configuration file for CrediTech Intelligence Platform
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys from .env file
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
FRED_API_KEY = os.getenv("FRED_API_KEY")

# App Configuration
PAGE_TITLE = "Creditech Intelligence Platform"
PAGE_ICON = "📊"
LAYOUT = "wide"
INITIAL_SIDEBAR_STATE = "expanded"

# Available tickers for analysis
TICKER_LIST = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 
    'JPM', 'JNJ', 'XOM', 'WMT', 'DIS'
]

# Default analysis period
DEFAULT_DAYS_BACK = 90
MIN_DAYS = 30
MAX_DAYS = 365

# Cache TTL values (in seconds)
STOCK_CACHE_TTL = 3600  # 1 hour
NEWS_CACHE_TTL = 1800   # 30 minutes
MACRO_CACHE_TTL = 86400 # 24 hours

# Credit score thresholds
EXCELLENT_THRESHOLD = 80
GOOD_THRESHOLD = 65
FAIR_THRESHOLD = 50

# Technical indicators
RSI_WINDOW = 14
MA_50_WINDOW = 50
MA_200_WINDOW = 200
VOLATILITY_WINDOW = 30
