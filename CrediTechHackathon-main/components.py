import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import shap
from datetime import datetime
from utils import get_credit_rating, format_currency, format_percentage

# Set global font color to black for all plots
plt.rcParams['text.color'] = 'black'
plt.rcParams['axes.labelcolor'] = 'black'
plt.rcParams['xtick.color'] = 'black'
plt.rcParams['ytick.color'] = 'black'
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

def render_header():
    """Render the main header"""
    st.markdown("""
    <style>
        /* Fix text color issues */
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
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="font-size: 3.5rem; color: #1f77b4; margin-bottom: 1rem;">
            Creditech Intelligence Platform
        </h1>
        <p style="font-size: 1.2rem; color: #666; max-width: 800px; margin: 0 auto;">
            Real-time credit risk assessment with AI-powered explanations. Monitor companies, analyze credit scores, 
            and understand the factors driving risk assessments with transparent, explainable AI.
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar():
    """Render the sidebar configuration"""
    st.sidebar.header("🔧 Configuration Panel")
    
    ticker_list = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'JPM', 'JNJ', 'XOM', 'WMT', 'DIS']
    selected_ticker = st.sidebar.selectbox('Select Company Ticker', ticker_list)
    days_back = st.sidebar.slider('Analysis Period (days)', 30, 365, 90)
    update_btn = st.sidebar.button('🔄 Update Data', type='primary')
    
    # ADD DEBUG TOGGLE
    debug_mode = st.sidebar.checkbox("🐛 Debug Mode", value=True)
    
    st.sidebar.markdown("---")
    st.sidebar.info("**Note:** Data updates may take a few moments as we fetch real-time information from financial APIs.")
    
    return selected_ticker, days_back, update_btn, debug_mode

def render_debug_info(selected_ticker, stock_data, news_data, macro_data, credit_score, feature_importance, model, shap_values, features, debug_mode=False):
    """Render debug information in sidebar"""
    if debug_mode:
        st.sidebar.markdown("---")
        st.sidebar.subheader("🔍 DEBUG Information")
        
        st.sidebar.write(f"**Selected Ticker:** {selected_ticker}")
        st.sidebar.write(f"**Stock Data Rows:** {len(stock_data) if not stock_data.empty else 0}")
        st.sidebar.write(f"**News Articles:** {len(news_data) if not news_data.empty else 0}")
        st.sidebar.write(f"**Macro Data Keys:** {list(macro_data.keys()) if macro_data else 'None'}")
        st.sidebar.write(f"**Credit Score:** {credit_score}")
        st.sidebar.write(f"**Feature Importance Count:** {len(feature_importance) if feature_importance else 0}")
        st.sidebar.write(f"**ML Model Loaded:** {model is not None}")
        st.sidebar.write(f"**SHAP Values:** {shap_values is not None}")
        st.sidebar.write(f"**Features Shape:** {features.shape if features is not None else 'None'}")
        
        # Show refresh status
        if 'force_refresh' in st.session_state:
            st.sidebar.write(f"**Force Refresh:** {st.session_state.force_refresh}")

def render_company_overview(stock_data, stock_info, credit_score):
    """Render company overview section"""
    company_name = stock_info.get('longName', 'N/A')
    
    col1, col2, col3 = st.columns(3)
    
    # Company Profile
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.subheader("🏢 Company Profile")
        st.write(f"**Name:** {company_name}")
        st.write(f"**Sector:** {stock_info.get('sector', 'N/A')}")
        st.write(f"**Industry:** {stock_info.get('industry', 'N/A')}")
        st.write(f"**Employees:** {stock_info.get('fullTimeEmployees', 'N/A')}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Market Metrics
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.subheader("📈 Market Metrics")
        if not stock_data.empty:
            current_price = stock_data['Close'].iloc[-1]
            prev_close = stock_data['Close'].iloc[-2] if len(stock_data) > 1 else current_price
            price_change = ((current_price - prev_close) / prev_close * 100) if prev_close else 0
            price_color = "green" if price_change >= 0 else "red"
            
            st.write(f"**Price:** {format_currency(current_price)}")
            st.write(f"**Change:** <span style='color:{price_color}'>{format_percentage(price_change)}</span>", unsafe_allow_html=True)
            if 'Volatility' in stock_data.columns and not pd.isna(stock_data['Volatility'].iloc[-1]):
                st.write(f"**Volatility:** {stock_data['Volatility'].iloc[-1]:.4f}")
            if 'RSI' in stock_data.columns and not pd.isna(stock_data['RSI'].iloc[-1]):
                rsi = stock_data['RSI'].iloc[-1]
                rsi_status = "Overbought" if rsi > 70 else "Oversold" if rsi < 30 else "Neutral"
                st.write(f"**RSI:** {rsi:.1f} ({rsi_status})")
        else:
            st.write("**Price:** N/A")
            st.write("**Change:** N/A")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Credit Assessment
    with col3:
        rating, score_color, card_class = get_credit_rating(credit_score)
        
        st.markdown(f'<div class="metric-card {card_class}">', unsafe_allow_html=True)
        st.subheader("📊 Credit Assessment")
        st.markdown(f"**Credit Score:** <span style='color:{score_color}; font-size: 24px;'>{credit_score:.1f}/100</span>", unsafe_allow_html=True)
        st.markdown(f"**Rating:** <span style='color:{score_color};'>{rating}</span>", unsafe_allow_html=True)
        st.write(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        st.markdown('</div>', unsafe_allow_html=True)

def render_score_explanation(feature_importance, impact_direction, credit_score, debug_mode=False):
    """Render credit score explanation tab"""
    # DEBUG INFO
    if debug_mode:
        st.error("🔧 DEBUG: Score Explanation Component Called!")
        st.write(f"Credit Score: {credit_score}")
        st.write(f"Feature Importance Keys: {list(feature_importance.keys()) if feature_importance else 'None'}")
        st.write(f"Impact Direction: {impact_direction}")
    
    st.subheader("Credit Score Explanation")
    
    if feature_importance and impact_direction:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Feature importance visualization
            st.write("**🔍 Factors influencing the credit score:**")
            
            # Create a better feature importance visualization
            fi_df = pd.DataFrame({
                'Feature': list(feature_importance.keys()),
                'Importance': list(feature_importance.values()),
                'Impact': [impact_direction.get(f, 'neutral') for f in feature_importance.keys()]
            })
            fi_df = fi_df.sort_values('Importance', ascending=True)
            
            # Create horizontal bar chart with matplotlib
            fig, ax = plt.subplots(figsize=(10, 8))
            colors = ['#2ecc71' if imp == 'positive' else '#e74c3c' for imp in fi_df['Impact']]
            ax.barh(fi_df['Feature'], fi_df['Importance'], color=colors)
            ax.set_xlabel('Importance (%)')
            ax.set_title('Feature Impact on Credit Score')
            ax.grid(axis='x', alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig)
        
        with col2:
            st.write("**💡 Key Insights:**")
            
            # Generate insights based on feature importance
            top_factors = fi_df.nlargest(3, 'Importance')
            for _, row in top_factors.iterrows():
                feature = row['Feature']
                importance = row['Importance']
                
                # Create human-readable feature names
                readable_names = {
                    'Volatility': 'Stock Volatility',
                    'PriceVs50': '50-Day Price Trend',
                    'PriceVs200': '200-Day Price Trend',
                    'RSI': 'Relative Strength Index',
                    'NewsSentiment': 'News Sentiment',
                    'NewsVolatility': 'News Sentiment Volatility',
                    'NewsCount': 'News Volume',
                    'GDPGrowth': 'GDP Growth',
                    'Inflation': 'Inflation Rate',
                    'Unemployment': 'Unemployment Rate',
                    'InterestRate': 'Interest Rates'
                }
                
                readable_feature = readable_names.get(feature, feature)
                
                if row['Impact'] == 'positive':
                    st.success(f"**{readable_feature}** is helping the score (+{importance:.1f}%)")
                else:
                    st.error(f"**{readable_feature}** is hurting the score (-{importance:.1f}%)")
            
            # Overall summary
            if credit_score >= 70:
                st.success("**Overall:** Strong financial health with positive indicators.")
            elif credit_score >= 50:
                st.warning("**Overall:** Moderate financial health with mixed signals.")
            else:
                st.error("**Overall:** Weak financial health with several risk factors.")
    else:
        st.warning("Unable to generate feature importance analysis.")

def render_historical_trends(stock_data, debug_mode=False):
    """Render historical trends tab"""
    # DEBUG INFO
    if debug_mode:
        st.error("🔧 DEBUG: Historical Trends Component Called!")
        st.write(f"Stock Data Rows: {len(stock_data) if not stock_data.empty else 0}")
        st.write(f"Stock Columns: {list(stock_data.columns) if not stock_data.empty else 'Empty'}")
    
    st.subheader("Historical Trends")
    
    if not stock_data.empty:
        # Create subplots for price and volatility
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))
        
        # Plot price
        ax1.plot(stock_data.index, stock_data['Close'], label='Price', linewidth=2)
        if 'MA_50' in stock_data.columns:
            ax1.plot(stock_data.index, stock_data['MA_50'], label='50-Day MA', alpha=0.7)
        if 'MA_200' in stock_data.columns:
            ax1.plot(stock_data.index, stock_data['MA_200'], label='200-Day MA', alpha=0.7)
        ax1.set_ylabel('Price ($)')
        ax1.set_title('Stock Price with Moving Averages')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot volatility if available
        if 'Volatility' in stock_data.columns:
            ax2.plot(stock_data.index, stock_data['Volatility'], color='orange', linewidth=2)
            ax2.set_ylabel('Volatility')
            ax2.set_title('Price Volatility')
            ax2.grid(True, alpha=0.3)
        
        # Plot RSI if available
        if 'RSI' in stock_data.columns:
            ax3.plot(stock_data.index, stock_data['RSI'], color='purple', linewidth=2)
            ax3.axhline(y=70, color='red', linestyle='--', alpha=0.7, label='Overbought (70)')
            ax3.axhline(y=30, color='green', linestyle='--', alpha=0.7, label='Oversold (30)')
            ax3.set_ylabel('RSI')
            ax3.set_title('Relative Strength Index')
            ax3.legend()
            ax3.grid(True, alpha=0.3)
        
        plt.tight_layout()
        st.pyplot(fig)
    else:
        st.warning("Insufficient historical data available.")

def render_news_sentiment(news_data, debug_mode=False):
    """Render news sentiment tab"""
    # DEBUG INFO
    if debug_mode:
        st.error("🔧 DEBUG: News Sentiment Component Called!")
        st.write(f"News Articles: {len(news_data) if not news_data.empty else 0}")
    
    st.subheader("News Sentiment Analysis")
    
    if not news_data.empty:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Create sentiment chart
            fig, ax = plt.subplots(figsize=(10, 4))
            news_data['date'] = pd.to_datetime(news_data['date'])
            daily_sentiment = news_data.groupby('date')['sentiment'].mean().reset_index()
            
            ax.plot(daily_sentiment['date'], daily_sentiment['sentiment'], marker='o', linewidth=2)
            ax.axhline(y=0, color='gray', linestyle='--', alpha=0.7)
            ax.fill_between(daily_sentiment['date'], daily_sentiment['sentiment'], 0, 
                           where=daily_sentiment['sentiment'] >= 0, color='green', alpha=0.3)
            ax.fill_between(daily_sentiment['date'], daily_sentiment['sentiment'], 0, 
                           where=daily_sentiment['sentiment'] < 0, color='red', alpha=0.3)
            ax.set_ylabel('Sentiment Score')
            ax.set_title('Daily News Sentiment Trend')
            ax.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            plt.tight_layout()
            st.pyplot(fig)
        
        with col2:
            # Sentiment statistics
            avg_sentiment = news_data['sentiment'].mean()
            pos_news = len(news_data[news_data['sentiment'] > 0.1])
            neg_news = len(news_data[news_data['sentiment'] < -0.1])
            total_news = len(news_data)
            
            st.metric("Average Sentiment", f"{avg_sentiment:.2f}")
            st.metric("Positive News", f"{pos_news}/{total_news}")
            st.metric("Negative News", f"{neg_news}/{total_news}")
        
        # Show recent news articles
        st.write("**📰 Recent News Articles:**")
        for _, article in news_data.head(8).iterrows():
            sentiment = article['sentiment']
            if sentiment > 0.1:
                sentiment_icon = "✅"
                sentiment_color = "green"
            elif sentiment < -0.1:
                sentiment_icon = "❌"
                sentiment_color = "red"
            else:
                sentiment_icon = "➖"
                sentiment_color = "gray"
            
            with st.expander(f"{sentiment_icon} {article['title']}"):
                st.caption(f"{article['date']} | {article['source']} | Sentiment: <span style='color:{sentiment_color}'>{sentiment:.2f}</span>", unsafe_allow_html=True)
                st.write(f"{article['description']}")
                st.markdown(f"[Read more]({article['url']})")
    else:
        st.info("No recent news articles found for this company.")

def render_macro_factors(macro_data, debug_mode=False):
    """Render macroeconomic factors tab"""
    # DEBUG INFO
    if debug_mode:
        st.error("🔧 DEBUG: Macro Factors Component Called!")
        st.write(f"Macro Data: {macro_data}")
    
    st.subheader("Macroeconomic Factors")
    
    # Display macroeconomic indicators
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("GDP Growth", f"{macro_data['GDP Growth']:.2f}%", 
                 help="Annual GDP growth rate - higher is better for companies")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Inflation Rate", f"{macro_data['Inflation']:.2f}%",
                 help="Consumer Price Index - lower is generally better")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Unemployment Rate", f"{macro_data['Unemployment']:.2f}%",
                 help="Percentage of unemployed workforce - lower is better")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Interest Rate", f"{macro_data['Interest Rate']:.2f}%",
                 help="Federal funds rate - lower is better for borrowing costs")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Explanation of macroeconomic impacts
    st.info("""
    **How macroeconomic factors influence credit scores:**
    - **GDP Growth:** Strong economic growth generally supports company performance and revenue
    - **Inflation:** High inflation can increase operational costs and reduce consumer purchasing power
    - **Unemployment:** High unemployment may indicate economic weakness and reduced consumer spending
    - **Interest Rates:** Higher rates increase borrowing costs for companies and can reduce investment
    """)

def render_ml_insights(model, shap_values, features, debug_mode=False):
    """Render machine learning insights tab"""
    # DEBUG INFO
    if debug_mode:
        st.error("🔧 DEBUG: ML Insights Component Called!")
        st.write(f"ML Model: {model is not None}")
        st.write(f"SHAP Values: {shap_values is not None}")
        st.write(f"Features Shape: {features.shape if features is not None else 'None'}")
        st.write(f"Features Columns: {features.columns.tolist() if features is not None else 'None'}")
    
    st.subheader("Machine Learning Insights")
    
    if model is not None and shap_values is not None:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🤖 Model Information**")
            st.write(f"**Algorithm:** Random Forest Regressor")
            st.write(f"**Estimators:** {model.n_estimators}")
            st.write(f"**Features:** {len(features.columns)}")
            
            # Feature importance from the model
            st.write("**📊 Model Feature Importance**")
            model_importance = pd.DataFrame({
                'Feature': features.columns,
                'Importance': model.feature_importances_
            }).sort_values('Importance', ascending=True)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.barh(model_importance['Feature'], model_importance['Importance'])
            ax.set_xlabel('Importance')
            ax.set_title('Model Feature Importance')
            ax.grid(axis='x', alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig)
        
        with col2:
            st.write("**📈 SHAP Explanation**")
            
            # Create SHAP summary plot
            fig, ax = plt.subplots(figsize=(10, 6))
            shap.summary_plot(shap_values, features, feature_names=features.columns, show=False)
            plt.tight_layout()
            st.pyplot(fig)
            
            st.info("""
            **SHAP Explanation:**
            - **Right (Red):** Features that increase risk (decrease credit score)
            - **Left (Blue):** Features that decrease risk (increase credit score)
            - **Position:** Impact magnitude
            - **Color:** Feature value (high vs low)
            """)
    else:
        st.warning(
            "ML model details are not available for the current analysis. "
            "This may be due to missing data, a model training issue, or an unsupported ticker. "
            "Please check your data selection or try updating the data."
        )