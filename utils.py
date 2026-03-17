"""
Utility functions for UPI Fraud Detection System
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
from datetime import datetime

MODEL_FILE = "fraud_detection_model.pkl"
ENCODER_FILE = "label_encoder.pkl"

def load_and_prepare_data(csv_file: str):
    """Load and prepare the dataset"""
    try:
        df = pd.read_csv(csv_file)
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def add_fraud_labels(df):
    """Add fraud labels to dataset based on balance variations"""
    df['is_fraudulent'] = 0
    
    for idx, row in df.iterrows():
        old_balance = float(row['Old_Balance'])
        transaction_amount = float(row['Transaction_Amount'])
        new_balance = float(row['New_Balance'])
        
        # Calculate expected balance
        expected_new_balance = old_balance - transaction_amount
        
        # If difference is significant, mark as fraudulent
        balance_diff = abs(expected_new_balance - new_balance)
        
        if balance_diff > 0.5:  # Allow small floating point differences
            df.loc[idx, 'is_fraudulent'] = 1
        elif transaction_amount > old_balance:  # Amount > balance
            df.loc[idx, 'is_fraudulent'] = 1
        elif new_balance < 100 and transaction_amount > 5000:  # Suspicious pattern
            df.loc[idx, 'is_fraudulent'] = 1
    
    return df

def train_fraud_detection_model(df):
    """Train a fraud detection model"""
    try:
        # Prepare features
        X = df[['Transaction_Amount', 'Old_Balance', 'New_Balance']].copy()
        y = df['is_fraudulent'].copy()
        
        # Encode transaction type
        le = LabelEncoder()
        transaction_type_encoded = le.fit_transform(df['Transaction_Type'])
        X['Transaction_Type_Encoded'] = transaction_type_encoded
        
        # Create and train model
        model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
        model.fit(X, y)
        
        # Save model and encoder
        joblib.dump(model, MODEL_FILE)
        joblib.dump(le, ENCODER_FILE)
        
        return model, le
    except Exception as e:
        print(f"Error training model: {e}")
        return None, None

def load_model():
    """Load pre-trained model"""
    try:
        if os.path.exists(MODEL_FILE) and os.path.exists(ENCODER_FILE):
            model = joblib.load(MODEL_FILE)
            le = joblib.load(ENCODER_FILE)
            return model, le
        return None, None
    except Exception as e:
        print(f"Error loading model: {e}")
        return None, None

def predict_fraud(transaction_type: str, amount: float, old_balance: float, 
                 new_balance: float, le=None, model=None):
    """Predict if a transaction is fraudulent based on balance variations"""
    try:
        # Calculate expected balance
        expected_new_balance = old_balance - amount
        
        # Calculate balance difference
        balance_diff = abs(expected_new_balance - new_balance)
        
        # Fraud indicators
        is_fraudulent = 0
        probability = 0.0
        
        # Check fraud conditions
        if balance_diff > 0.5:
            is_fraudulent = 1
            probability = min(balance_diff / 1000, 1.0)
        elif amount > old_balance:
            is_fraudulent = 1
            probability = 0.75
        elif new_balance < 100 and amount > 5000:
            is_fraudulent = 1
            probability = 0.65
        else:
            probability = balance_diff / 1000 if balance_diff > 0 else 0.0
        
        # If ML model is available, use its prediction
        if model is not None and le is not None:
            try:
                type_encoded = le.transform([transaction_type])[0]
            except:
                type_encoded = 0
            
            features = np.array([[amount, old_balance, new_balance, type_encoded]])
            model_prediction = model.predict(features)[0]
            model_probability = model.predict_proba(features)[0][1]
            
            # Use balance-based detection as primary, model as secondary confirmation
            if is_fraudulent == 1:
                probability = max(probability, model_probability)
            else:
                is_fraudulent = int(model_prediction)
                probability = model_probability
        
        return int(is_fraudulent), float(probability)
    except Exception as e:
        print(f"Error making prediction: {e}")
        return 0, 0.0

def format_currency(amount: float) -> str:
    """Format amount as currency"""
    return f"₹ {amount:,.2f}"

def format_date(date_str: str) -> str:
    """Format date string"""
    try:
        dt = datetime.fromisoformat(date_str)
        return dt.strftime("%d-%m-%Y %H:%M:%S")
    except:
        return date_str

def get_risk_level(probability: float) -> tuple:
    """Get risk level and color based on fraud probability"""
    if probability >= 0.8:
        return "CRITICAL", "🔴"
    elif probability >= 0.6:
        return "HIGH", "🟠"
    elif probability >= 0.4:
        return "MEDIUM", "🟡"
    else:
        return "LOW", "🟢"

def get_transaction_stats(transactions_list: list) -> dict:
    """Calculate transaction statistics"""
    if not transactions_list:
        return {
            'total': 0,
            'fraudulent': 0,
            'legitimate': 0,
            'fraud_percentage': 0
        }
    
    total = len(transactions_list)
    fraudulent = sum(1 for t in transactions_list if t.get('is_fraudulent') == 1)
    legitimate = total - fraudulent
    
    return {
        'total': total,
        'fraudulent': fraudulent,
        'legitimate': legitimate,
        'fraud_percentage': (fraudulent / total * 100) if total > 0 else 0
    }
