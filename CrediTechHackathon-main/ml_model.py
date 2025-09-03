"""
Machine Learning module for CrediTech Intelligence Platform
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import shap
from utils import get_credit_rating
import streamlit as st


class CreditScoreModel:
    def __init__(self):
        self.model = None
        self.feature_names = None
    
    def calculate_credit_score(self, stock_data, news_data, macro_data):
        """Calculate credit score using ML model"""
        if stock_data.empty or len(stock_data) < 50:
            return 75, {}, {}, pd.DataFrame(), None, None
        
        try:
            # Feature engineering
            latest = stock_data.iloc[-1]
            volatility = latest['Volatility'] if not pd.isna(latest['Volatility']) else 0.3
            latest_close = latest['Close']
            
            # Calculate moving averages
            ma_50 = stock_data['MA_50'].iloc[-1] if not pd.isna(stock_data['MA_50'].iloc[-1]) else latest_close
            ma_200 = stock_data['MA_200'].iloc[-1] if not pd.isna(stock_data['MA_200'].iloc[-1]) else latest_close
            
            # Price trends
            price_vs_50 = (latest_close / ma_50 - 1) * 100
            price_vs_200 = (latest_close / ma_200 - 1) * 100
            
            # Technical indicators
            rsi = latest['RSI'] if not pd.isna(latest['RSI']) else 50
            
            # News sentiment
            if not news_data.empty and 'sentiment' in news_data.columns:
                news_sentiment = news_data['sentiment'].mean()
                news_volatility = news_data['sentiment'].std()
                news_count = len(news_data)
            else:
                news_sentiment = 0
                news_volatility = 0
                news_count = 0
            
            # Prepare features for model
            features = pd.DataFrame({
                'Volatility': [volatility],
                'PriceVs50': [price_vs_50],
                'PriceVs200': [price_vs_200],
                'RSI': [rsi],
                'NewsSentiment': [news_sentiment],
                'NewsVolatility': [news_volatility],
                'NewsCount': [news_count],
                'GDPGrowth': [macro_data['GDP Growth']],
                'Inflation': [macro_data['Inflation']],
                'Unemployment': [macro_data['Unemployment']],
                'InterestRate': [macro_data['Interest Rate']]
            })
            
            # Fill NaN values
            features = features.fillna(0)
            
            # Create target variable (proxy for credit risk - higher volatility = higher risk)
            target_volatility = volatility * 100  # Scale for better model performance
            
            # Train a simple Random Forest model
            X_train = features.values
            y_train = [target_volatility]
            
            self.model = RandomForestRegressor(n_estimators=100, random_state=42)
            self.model.fit(X_train, y_train)
            
            # Predict risk score (inverted and scaled to 0-100)
            predicted_risk = self.model.predict(X_train)[0]
            credit_score = max(0, min(100, 100 - (predicted_risk * 2)))
            
            # Calculate SHAP values for explainability
            explainer = shap.TreeExplainer(self.model)
            shap_values = explainer.shap_values(X_train)
            
            # Get feature importance
            self.feature_names = features.columns.tolist()
            importance_values = np.abs(shap_values[0]).tolist()
            
            feature_importance = dict(zip(self.feature_names, importance_values))
            
            # Normalize importance to sum to 100
            total_importance = sum(feature_importance.values())
            if total_importance > 0:
                for key in feature_importance:
                    feature_importance[key] = (feature_importance[key] / total_importance) * 100
            
            # Determine direction of impact
            impact_direction = {}
            for i, feature in enumerate(self.feature_names):
                # For most features, negative SHAP value means good for credit score
                if shap_values[0][i] < 0:
                    impact_direction[feature] = 'positive'
                else:
                    impact_direction[feature] = 'negative'
            
            # Special cases
            if 'NewsSentiment' in impact_direction:
                impact_direction['NewsSentiment'] = 'positive' if news_sentiment > 0 else 'negative'
            
            if 'GDPGrowth' in impact_direction:
                impact_direction['GDPGrowth'] = 'positive' if macro_data['GDP Growth'] > 0 else 'negative'
            
            return credit_score, feature_importance, impact_direction, features, self.model, shap_values
            
        except Exception as e:
            st.error(f"Error in credit score calculation: {str(e)}")
            return 75, {}, {}, pd.DataFrame(), None, None
    
    def get_model_info(self):
        """Get model information"""
        if self.model is None:
            return None
        
        return {
            'algorithm': 'Random Forest Regressor',
            'estimators': self.model.n_estimators,
            'features': len(self.feature_names) if self.feature_names else 0,
            'feature_names': self.feature_names
        }
