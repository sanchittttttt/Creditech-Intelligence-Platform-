"""
Utility functions for CrediTech Intelligence Platform
"""
import numpy as np
import pandas as pd
from textblob import TextBlob
from config import RSI_WINDOW, MA_50_WINDOW, MA_200_WINDOW, VOLATILITY_WINDOW


def calculate_rsi(prices, window=RSI_WINDOW):
    """Calculate Relative Strength Index"""
    deltas = np.diff(prices)
    seed = deltas[:window+1]
    up = seed[seed >= 0].sum()/window
    down = -seed[seed < 0].sum()/window
    rs = up/down
    rsi = np.zeros_like(prices)
    rsi[:window] = 100. - 100./(1. + rs)

    for i in range(window, len(prices)):
        delta = deltas[i-1]
        if delta > 0:
            up_val = delta
            down_val = 0.
        else:
            up_val = 0.
            down_val = -delta

        up = (up*(window-1) + up_val)/window
        down = (down*(window-1) + down_val)/window
        rs = up/down
        rsi[i] = 100. - 100./(1. + rs)

    return rsi


def calculate_technical_indicators(stock_data):
    """Calculate all technical indicators for stock data"""
    if stock_data.empty:
        return stock_data
    
    # Calculate daily returns and volatility
    stock_data['Daily Return'] = stock_data['Close'].pct_change()
    stock_data['Volatility'] = stock_data['Daily Return'].rolling(window=VOLATILITY_WINDOW).std() * np.sqrt(252)
    
    # Calculate moving averages
    stock_data['MA_50'] = stock_data['Close'].rolling(window=MA_50_WINDOW).mean()
    stock_data['MA_200'] = stock_data['Close'].rolling(window=MA_200_WINDOW).mean()
    
    # Calculate RSI
    stock_data['RSI'] = calculate_rsi(stock_data['Close'])
    
    return stock_data


def analyze_sentiment(text):
    """Analyze sentiment of text using TextBlob"""
    try:
        analysis = TextBlob(str(text))
        return analysis.sentiment.polarity
    except:
        return 0


def get_credit_rating(score):
    """Get credit rating based on score"""
    if score >= 80:
        return "Excellent", "green", "positive-impact"
    elif score >= 65:
        return "Good", "blue", "positive-impact"
    elif score >= 50:
        return "Fair", "orange", ""
    else:
        return "Poor", "red", "negative-impact"


def format_currency(value):
    """Format value as currency"""
    return f"${value:,.2f}"


def format_percentage(value):
    """Format value as percentage"""
    return f"{value:+.2f}%"
