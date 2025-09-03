# CrediTech Intelligence Platform - Clean Architecture

A modern, clean, and modular credit intelligence platform built with Streamlit and Python.

## 🏗️ Project Structure

```
CrediTech-Hackathon-main/
├── app.py                 # Main application entry point
├── config.py              # Configuration and constants
├── data_fetcher.py        # Data fetching and API integration
├── ml_model.py            # Machine learning and credit scoring
├── components.py          # UI components and visualizations
├── utils.py               # Utility functions and helpers
├── requirements.txt       # Python dependencies
└── README_NEW.md         # This file
```

## 🚀 Features

- **Modular Architecture**: Clean separation of concerns
- **Real-time Data**: Live stock, news, and economic data
- **AI-Powered Scoring**: Machine learning credit risk assessment
- **Explainable AI**: SHAP-based feature importance analysis
- **Beautiful UI**: Modern, responsive dashboard design
- **Performance**: Optimized with caching and efficient data processing

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd CrediTech-Hackathon-main
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys** (optional)
   - Edit `config.py` to add your NewsAPI and FRED API keys
   - Or use the default fallback data

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 📁 Module Overview

### `app.py` - Main Application
- Orchestrates all components
- Handles page configuration and styling
- Manages application flow and state

### `config.py` - Configuration
- API keys and endpoints
- Application settings
- Constants and thresholds

### `data_fetcher.py` - Data Layer
- Stock data from Yahoo Finance
- News sentiment from NewsAPI
- Economic indicators from FRED
- Caching and error handling

### `ml_model.py` - Machine Learning
- Credit score calculation
- Feature engineering
- SHAP explainability
- Model training and prediction

### `components.py` - UI Components
- Dashboard sections
- Charts and visualizations
- Responsive layouts
- Modern styling

### `utils.py` - Utilities
- Technical indicators (RSI, Moving Averages)
- Data formatting
- Helper functions

## 🎨 UI Improvements

- **Gradient Backgrounds**: Modern color schemes
- **Card-based Layout**: Clean, organized information display
- **Responsive Design**: Works on all screen sizes
- **Interactive Elements**: Hover effects and smooth transitions
- **Professional Typography**: Clear, readable text hierarchy

## 🔧 Configuration

### API Keys (Optional)
```python
# config.py
NEWS_API_KEY = "your_newsapi_key_here"
FRED_API_KEY = "your_fred_key_here"
```

### Customization
- Modify thresholds in `config.py`
- Adjust styling in `components.py`
- Add new features in respective modules

## 📊 Usage

1. **Select Company**: Choose from predefined ticker list
2. **Set Period**: Adjust analysis timeframe (30-365 days)
3. **Explore Tabs**:
   - **Score Explanation**: Feature importance and insights
   - **Historical Trends**: Price charts and technical indicators
   - **News Sentiment**: Recent news and sentiment analysis
   - **Macro Factors**: Economic indicators
   - **ML Insights**: Model details and SHAP explanations

## 🚀 Performance Features

- **Smart Caching**: TTL-based data caching
- **Lazy Loading**: Load data only when needed
- **Error Handling**: Graceful fallbacks for API failures
- **Optimized Charts**: Efficient matplotlib rendering

## 🔒 Security

- No sensitive data in code
- API keys configurable via environment
- Input validation and sanitization
- Secure data handling practices

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

MIT License - see LICENSE file for details

## ⚠️ Disclaimer

This platform is for demonstration purposes only. Credit scores and assessments should not be used for financial decisions. Always consult with qualified financial professionals.

---

**Built with ❤️ using Streamlit and Python**
