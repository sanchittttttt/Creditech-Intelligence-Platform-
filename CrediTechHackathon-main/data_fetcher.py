"""
Data fetching module for CrediTech Intelligence Platform
"""
import streamlit as st
import pandas as pd
import yfinance as yf
from newsapi import NewsApiClient
from fredapi import Fred
from config import NEWS_API_KEY, FRED_API_KEY
from utils import calculate_technical_indicators, analyze_sentiment


class DataFetcher:
    def __init__(self):
        # Initialize API clients
        self.newsapi = NewsApiClient(api_key=NEWS_API_KEY)
        self.fred = Fred(api_key=FRED_API_KEY)
    
    def get_stock_data(self, ticker, period):
        """Fetch stock data from Yahoo Finance"""
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period=f"{period}d")
            info = stock.info
            
            # Calculate technical indicators
            hist = calculate_technical_indicators(hist)
            
            return hist, info
        except Exception as e:
            st.error(f"Error fetching stock data: {str(e)}")
            return pd.DataFrame(), {}
    
    def get_news(self, ticker, company_name):
        """Fetch news data from NewsAPI"""
        try:
            from newsapi import NewsApiClient
            from config import NEWS_API_KEY
        
            newsapi = NewsApiClient(api_key=NEWS_API_KEY)
            all_articles = self.newsapi.get_everything(
                q=company_name,
                language='en',
                sort_by='publishedAt',
                page_size=20
            )
            
            articles = []
            for article in all_articles['articles']:
                title = article.get('title', '')
                description = article.get('description', '') or ''
                text = f"{title} {description}"
                sentiment = analyze_sentiment(text)
                
                articles.append({
                    'date': article['publishedAt'][:10],
                    'title': title,
                    'description': description,
                    'source': article['source']['name'],
                    'url': article['url'],
                    'sentiment': sentiment
                })
            
            return pd.DataFrame(articles)
        except Exception as e:
            st.error(f"Error fetching news data: {str(e)}")
            return pd.DataFrame()
    
    def get_macro_data(self):
        """Fetch macroeconomic data from FRED"""
        try:
            macro_data = {}
            
            # Get GDP growth (real GDP)
            gdp = self.fred.get_series('GDPC1')
            macro_data['GDP Growth'] = gdp.pct_change().iloc[-1] * 100 if len(gdp) > 0 else 2.1
            
            # Get inflation data (CPI)
            cpi = self.fred.get_series('CPIAUCSL')
            macro_data['Inflation'] = cpi.pct_change(12).iloc[-1] * 100 if len(cpi) > 12 else 2.5
            
            # Get unemployment rate
            unrate = self.fred.get_series('UNRATE')
            macro_data['Unemployment'] = unrate.iloc[-1] if len(unrate) > 0 else 3.8
            
            # Get federal funds rate
            fedfunds = self.fred.get_series('FEDFUNDS')
            macro_data['Interest Rate'] = fedfunds.iloc[-1] if len(fedfunds) > 0 else 5.33
            
            return macro_data
            
        except Exception as e:
            st.error(f"Error fetching macroeconomic data: {str(e)}")
            # Return default values if API fails
            return {
                'GDP Growth': 2.1,
                'Inflation': 2.5,
                'Unemployment': 3.8,
                'Interest Rate': 5.33
            }
