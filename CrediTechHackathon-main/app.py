"""
Main application file for CrediTech Intelligence Platform
"""
import streamlit as st
from config import PAGE_TITLE, PAGE_ICON, LAYOUT, INITIAL_SIDEBAR_STATE
from data_fetcher import DataFetcher
from ml_model import CreditScoreModel
from components import (
    render_header, render_sidebar, render_company_overview,
    render_score_explanation, render_historical_trends,
    render_news_sentiment, render_macro_factors, render_ml_insights
)


def clear_component_caches():
    """Clear caches for components that aren't updating"""
    cache_keys = [k for k in st.session_state.keys() if 'cache' in k.lower()]
    for key in cache_keys:
        del st.session_state[key]


def main():
    """Main application function"""
    # Set page configuration
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout=LAYOUT,
        initial_sidebar_state=INITIAL_SIDEBAR_STATE
    )
    
    # Custom CSS for better styling and FONT FIX
    st.markdown("""
    <style>
        /* Fix all text colors to black/dark for readability */
        .main * {
            color: #000000 !important;
        }
        
        h1, h2, h3, h4, h5, h6 {
            color: #1a1a1a !important;
        }
        
        p, div, span {
            color: #333333 !important;
        }
        
        /* Ensure background is light */
        .main {
            background-color: #ffffff !important;
        }
        
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        .stTabs [data-baseweb="tab"] {
            height: 50px;
            white-space: pre-wrap;
            background-color: #f0f2f6;
            border-radius: 8px;
            color: #262730 !important;
            font-size: 14px;
            font-weight: 500;
        }
        .stTabs [aria-selected="true"] {
            background-color: #1f77b4;
            color: white !important;
        }
        .stExpander {
            background-color: white;
            border-radius: 10px;
            border: 1px solid #e0e0e0;
        }
        .stMetric {
            background-color: white;
            padding: 1rem;
            border-radius: 10px;
            border: 1px solid #e0e0e0;
        }
        
        /* Sidebar text */
        .css-1d391kg, .css-1vq4p4l {
            color: #000000 !important;
        }
        
        /* Input fields and buttons */
        .stTextInput, .stSelectbox, .stButton>button {
            color: #000000 !important;
        }
        
        .stTextInput>div>div>input, .stSelectbox>div>div>select {
            color: #000000 !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state for force refresh
    if 'force_refresh' not in st.session_state:
        st.session_state.force_refresh = False
    
    # Initialize components
    data_fetcher = DataFetcher()
    ml_model = CreditScoreModel()
    
    # Render header
    render_header()
    
    # Render sidebar and get user inputs
    selected_ticker, days_back, update_btn, debug_mode = render_sidebar()
    
    # Force refresh when button is clicked
    if update_btn:
        st.session_state.force_refresh = True
        st.rerun()
    
    if st.session_state.force_refresh:
        # Clear specific caches
        st.cache_data.clear()
        clear_component_caches()
        st.session_state.force_refresh = False
    
    # Load data with error handling
    try:
        with st.spinner('🔄 Fetching real-time data from financial APIs...'):
            stock_data, stock_info = data_fetcher.get_stock_data(selected_ticker, days_back)
            company_name = stock_info.get('longName', selected_ticker)
            news_data = data_fetcher.get_news(selected_ticker, company_name)
            macro_data = data_fetcher.get_macro_data()
    except Exception as e:
        st.error(f"❌ Error fetching data: {str(e)}")
        st.stop()
    
    # Calculate credit score using ML model with error handling
    try:
        credit_score, feature_importance, impact_direction, features, model, shap_values = ml_model.calculate_credit_score(
            stock_data, news_data, macro_data
        )
    except Exception as e:
        st.error(f"❌ Error calculating credit score: {str(e)}")
        st.stop()
    
    # Render company overview
    render_company_overview(stock_data, stock_info, credit_score)
    
    st.divider()
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📋 Score Explanation", 
        "📈 Historical Trends", 
        "📰 News Sentiment", 
        "🌍 Macro Factors", 
        "🤖 ML Insights"
    ])
    
    # Render each tab with error handling
    with tab1:
        try:
            render_score_explanation(feature_importance, impact_direction, credit_score)
        except Exception as e:
            st.error(f"Error rendering score explanation: {e}")
    
    with tab2:
        try:
            render_historical_trends(stock_data)
        except Exception as e:
            st.error(f"Error rendering historical trends: {e}")
    
    with tab3:
        try:
            render_news_sentiment(news_data)
        except Exception as e:
            st.error(f"Error rendering news sentiment: {e}")
    
    with tab4:
        try:
            render_macro_factors(macro_data)
        except Exception as e:
            st.error(f"Error rendering macro factors: {e}")
    
    with tab5:
        try:
            render_ml_insights(model, shap_values, features)
        except Exception as e:
            st.error(f"Error rendering ML insights: {e}")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem 0;">
        <p><strong>CrediTech Intelligence Platform</strong> | Built with ❤️ using Streamlit</p>
        <p><small>This platform is for demonstration purposes only. Always consult with qualified financial professionals.</small></p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()