# CrediTech-Hackathon
Explainable CrediTech Intelligence Platform
📊 Creditech Hackathon: Explainable Credit Intelligence Platform
🏆 Project Overview
A real-time explainable credit intelligence platform that provides AI-powered credit risk assessments with transparent explanations. Built for the Creditech Hackathon powered by Deep Root Investments.

🚀 Live Demo
https://static.streamlit.io/badges/streamlit_badge_black_white.svg

📋 Features
✅ Real-time stock data integration (Yahoo Finance)

✅ News sentiment analysis (NewsAPI)

✅ Macroeconomic indicators (FRED API)

✅ Machine Learning credit scoring (Random Forest)

✅ SHAP-based explainable AI

✅ Interactive dashboard with multiple visualization tabs

✅ Real-time data updates

🛠️ Tech Stack
Frontend: Streamlit

Data Processing: Pandas, NumPy

Machine Learning: Scikit-learn, SHAP

Data Sources: Yahoo Finance, NewsAPI, FRED API

Visualization: Matplotlib, Seaborn

NLP: TextBlob

📁 Project Structure
text
creditech-hackathon/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
├── .streamlit/           # Streamlit configuration
│   ├── config.toml       # App settings
│   └── secrets.toml      # API keys (not in repo)
└── assets/               # Documentation assets
    └── images/           # Screenshots
🏃‍♂️ Quick Start
Prerequisites
Python 3.8+

API keys from NewsAPI and FRED

Installation
bash
# Clone repository
git clone https://github.com/your-username/creditech-hackathon.git
cd creditech-hackathon

# Install dependencies
pip install -r requirements.txt

# Set up environment
mkdir .streamlit
cp .streamlit/secrets.example.toml .streamlit/secrets.toml
Configuration
Edit .streamlit/secrets.toml with your API keys:

toml
NEWS_API_KEY = "your_actual_newsapi_key"
FRED_API_KEY = "your_actual_fred_key"
Run Application
bash
streamlit run app.py
🎯 Usage
Select a company from the sidebar dropdown

Adjust analysis period (30-365 days)

Explore different tabs:

📋 Score Explanation: Feature importance and insights

📈 Historical Trends: Price and volatility charts

📰 News Sentiment: Recent news and sentiment analysis

🌍 Macro Factors: Economic indicators

🤖 ML Insights: Model details and SHAP explanations

🔧 API Setup
NewsAPI
Register at newsapi.org

Get your free API key (100 requests/day)

Add to secrets.toml: NEWS_API_KEY = "your_key"

FRED API
Create account at fred.stlouisfed.org

Generate API key from account settings

Add to secrets.toml: FRED_API_KEY = "your_key"

📊 Model Details
Algorithm: Random Forest Regressor

Target Variable: Volatility (proxy for credit risk)

Explainability: SHAP (SHapley Additive exPlanations)

Features: Technical indicators, news sentiment, macroeconomic data

Team Name: CodeCrafters

##Evaluation Criteria Addressed##
✅ Data Engineering & Pipeline (20%)

✅ Model Accuracy & Explainability (30%)

✅ Unstructured Data Integration (12.5%)

✅ User Experience & Dashboard (15%)

✅ Deployment & Real-time Updates (10%)

✅ Innovation (12.5%)
📝 License
This project is licensed under the MIT License - see LICENSE file for details.

⚠️ Disclaimer
This platform is for demonstration purposes only. The credit scores and assessments should not be used for financial decisions. Always consult with qualified financial professionals before making investment decisions.
