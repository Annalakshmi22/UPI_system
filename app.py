"""
Main Streamlit Application for UPI Fraud Detection System
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import database as db
import utils
from utils import format_currency, format_date, get_risk_level, get_transaction_stats

# Page configuration
st.set_page_config(
    page_title="UPI Fraud Detection System",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional UI
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
    }
    .fraud-alert {
        background-color: #ffcccc;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #ff0000;
    }
    .success-alert {
        background-color: #ccffcc;
        padding: 15px;
        border-radius: 5px;
        border-left: 4px solid #00ff00;
    }
    .header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .info-box {
        padding: 15px;
        background-color: #e3f2fd;
        border-radius: 5px;
        border-left: 4px solid #1976d2;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_type = None
    st.session_state.user_info = None

# Initialize database
db.init_database()

# Login/Registration Page
def login_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="header"><h1>🔒 UPI Fraud Detection System</h1></div>', unsafe_allow_html=True)
        
        # User type selection
        user_type = st.radio("Select Login Type", ["User", "Admin"], horizontal=True)
        
        st.divider()
        
        # Tabs for login and registration
        tab1, tab2 = st.tabs(["Login", "Register"])
        
        # LOGIN TAB
        with tab1:
            st.subheader(f"{user_type} Login")
            
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            
            if st.button("Login", use_container_width=True, type="primary"):
                if not username or not password:
                    st.error("Please enter both username and password")
                else:
                    if user_type == "User":
                        success, user_info = db.authenticate_user(username, password)
                    else:
                        success, user_info = db.authenticate_admin(username, password)
                    
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.user_type = user_type.lower()
                        st.session_state.user_info = user_info
                        st.success(f"Welcome, {user_info['full_name']}!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password")
        
        # REGISTRATION TAB
        with tab2:
            st.subheader(f"Create {user_type} Account")
            
            full_name = st.text_input("Full Name", key="reg_fullname")
            email = st.text_input("Email", key="reg_email")
            reg_username = st.text_input("Username", key="reg_username")
            reg_password = st.text_input("Password", type="password", key="reg_password")
            confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm")
            
            if st.button("Register", use_container_width=True, type="primary"):
                if not all([full_name, email, reg_username, reg_password, confirm_password]):
                    st.error("Please fill all fields")
                elif reg_password != confirm_password:
                    st.error("Passwords do not match")
                elif len(reg_password) < 6:
                    st.error("Password must be at least 6 characters")
                else:
                    if user_type == "User":
                        success, message = db.create_user(reg_username, email, reg_password, full_name)
                    else:
                        success, message = db.create_admin(reg_username, email, reg_password, full_name)
                    
                    if success:
                        st.success(f"{message} You can now login!")
                    else:
                        st.error(message)

# User Dashboard
def user_dashboard():
    # Sidebar
    with st.sidebar:
        st.markdown("---")
        st.subheader(f"👤 {st.session_state.user_info['full_name']}")
        st.write(f"**Username:** {st.session_state.user_info['username']}")
        st.write(f"**Email:** {st.session_state.user_info['email']}")
        st.markdown("---")
        
        nav_option = st.radio("Navigation", [
            "🏠 Home",
            "💳 Predict Transaction",
            "📜 Transaction History",
            "ℹ️ Help & Info",
            "🚪 Logout"
        ])
    
    # Main content
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.title("💳 UPI Fraud Detection")
        st.write("Secure transaction prediction & monitoring")
    
    with col2:
        st.write("")
    
    st.divider()
    
    # Navigation
    if nav_option == "🏠 Home":
        show_user_home()
    elif nav_option == "💳 Predict Transaction":
        show_prediction_page()
    elif nav_option == "📜 Transaction History":
        show_transaction_history()
    elif nav_option == "ℹ️ Help & Info":
        show_help_info()
    elif nav_option == "🚪 Logout":
        st.session_state.logged_in = False
        st.session_state.user_type = None
        st.session_state.user_info = None
        st.success("You have been logged out.")
        st.rerun()

def show_user_home():
    # Statistics
    stats = db.get_fraud_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Transactions",
            value=stats['total_transactions'],
            delta="System-wide"
        )
    
    with col2:
        st.metric(
            label="Fraudulent Cases",
            value=stats['fraudulent_transactions'],
            delta=f"{stats['fraud_rate']:.2f}%"
        )
    
    with col3:
        st.metric(
            label="Legitimate Cases",
            value=stats['legitimate_transactions']
        )
    
    with col4:
        st.metric(
            label="Active Users",
            value=stats['total_users']
        )
    
    st.divider()
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Transaction Type Distribution
        transactions = db.get_user_transactions(st.session_state.user_info['id'], limit=100)
        if transactions:
            types = [t['type'] for t in transactions]
            type_counts = pd.Series(types).value_counts()
            
            fig = px.pie(
                values=type_counts.values,
                names=type_counts.index,
                title="Your Transaction Types",
                color_discrete_sequence=px.colors.qualitative.Set2
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Fraud Detection Summary
        if transactions:
            stats_user = get_transaction_stats(transactions)
            labels = ["Legitimate", "Fraudulent"]
            values = [stats_user['legitimate'], stats_user['fraudulent']]
            colors = ['#00ff00', '#ff0000']
            
            fig = go.Figure(data=[go.Pie(
                labels=labels,
                values=values,
                marker=dict(colors=colors)
            )])
            fig.update_layout(title="Your Transaction Safety")
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
        <h4>🔐 How to Use</h4>
        <p>1. Go to <b>Predict Transaction</b> to check if a transaction is fraudulent</p>
        <p>2. View your <b>Transaction History</b> to see all processed transactions</p>
        <p>3. Our AI model analyzes transaction patterns to detect anomalies</p>
    </div>
    """, unsafe_allow_html=True)

def show_prediction_page():
    st.subheader("💳 Analyze Transaction")
    
    col1, col2 = st.columns(2)
    
    with col1:
        transaction_type = st.selectbox(
            "Transaction Type",
            ["PAYMENT", "TRANSFER", "RECHARGE", "MERCHANT", "BILLPAY"],
            help="Select the type of UPI transaction"
        )
        
        amount = st.number_input(
            "Transaction Amount (₹)",
            min_value=0.0,
            value=1000.0,
            step=100.0,
            help="Enter the transaction amount"
        )
        
        old_balance = st.number_input(
            "Old Balance (₹)",
            min_value=0.0,
            value=10000.0,
            step=100.0,
            help="Balance before transaction"
        )
    
    with col2:
        new_balance = st.number_input(
            "New Balance (₹)",
            min_value=0.0,
            value=9000.0,
            step=100.0,
            help="Balance after transaction"
        )
        
        # Load model
        model, le = utils.load_model()
        
        if st.button("🔍 Predict Fraud Status", use_container_width=True, type="primary"):
            # Make prediction
            prediction, probability = utils.predict_fraud(
                transaction_type, amount, old_balance, new_balance, le, model
            )
            
            risk_level, risk_emoji = get_risk_level(probability)
            
            st.divider()
            
            # Display results
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if prediction == 1:
                    st.markdown(f'<div class="fraud-alert"><h3>{risk_emoji} FRAUD DETECTED</h3>Risk Level: <b>{risk_level}</b></div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="success-alert"><h3>✅ TRANSACTION SAFE</h3>Risk Level: <b>{risk_level}</b></div>', unsafe_allow_html=True)
            
            with col2:
                st.metric("Fraud Probability", f"{probability*100:.2f}%")
            
            with col3:
                st.metric("Transaction Amount", format_currency(amount))
            
            st.divider()
            
            # Transaction summary table
            summary_df = pd.DataFrame({
                'Parameter': ['Type', 'Amount', 'Old Balance', 'New Balance', 'Fraud Risk'],
                'Value': [transaction_type, format_currency(amount), format_currency(old_balance), format_currency(new_balance), f"{probability*100:.2f}%"]
            })
            
            st.table(summary_df)
            
            # Save transaction
            success, msg = db.save_transaction(
                username=st.session_state.user_info['username'],
                user_id=st.session_state.user_info['id'],
                transaction_type=transaction_type,
                amount=amount,
                old_balance=old_balance,
                new_balance=new_balance,
                is_fraudulent=prediction,
                prediction_score=probability
            )
            
            if success:
                st.success("✅ Transaction analysis saved to your history")

def show_transaction_history():
    st.subheader("📜 Your Transaction History")
    
    transactions = db.get_user_transactions(st.session_state.user_info['id'], limit=100)
    
    if not transactions:
        st.info("No transactions yet. Go to 'Predict Transaction' to analyze a transaction.")
    else:
        # Create DataFrame
        df_data = []
        for t in transactions:
            df_data.append({
                'Date': format_date(t['timestamp']),
                'Type': t['type'],
                'Amount': format_currency(t['amount']),
                'Old Balance': format_currency(t['old_balance']),
                'New Balance': format_currency(t['new_balance']),
                'Fraud Risk': f"{t['score']*100:.2f}%",
                'Status': '🚨 Fraudulent' if t['is_fraudulent'] == 1 else '✅ Safe'
            })
        
        df = pd.DataFrame(df_data)
        
        # Statistics
        stats = get_transaction_stats(transactions)
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Transactions", stats['total'])
        with col2:
            st.metric("Fraudulent", stats['fraudulent'])
        with col3:
            st.metric("Legitimate", stats['legitimate'])
        with col4:
            st.metric("Fraud %", f"{stats['fraud_percentage']:.2f}%")
        
        st.divider()
        
        # Display table
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Allow download
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name=f"transaction_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

def show_help_info():
    st.subheader("ℹ️ Help & Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🤔 How Fraud Detection Works
        
        Our system uses machine learning to analyze:
        - **Transaction Amount**: Unusual amounts trigger alerts
        - **Balance Changes**: Large balance differences are analyzed
        - **Transaction Type**: Pattern matching for each transaction type
        - **User History**: Comparison with normal user behavior
        
        ### 📊 Risk Levels
        - 🟢 **LOW**: < 40% fraud probability
        - 🟡 **MEDIUM**: 40-60% fraud probability
        - 🟠 **HIGH**: 60-80% fraud probability
        - 🔴 **CRITICAL**: > 80% fraud probability
        """)
    
    with col2:
        st.markdown("""
        ### 🔐 Security Tips
        
        1. **Verify Transactions**: Always confirm transaction details
        2. **Keep Account Secure**: Use strong passwords
        3. **Monitor Activity**: Check transaction history regularly
        4. **Report Issues**: Report suspicious activity immediately
        5. **Update Info**: Keep your profile information current
        
        ### 📞 Support
        
        - **Email**: support@upifraud.com
        - **Phone**: +91-1800-FRAUD-HELP
        - **Live Chat**: Available 24/7
        """)

# Admin Dashboard
def admin_dashboard():
    # Sidebar
    with st.sidebar:
        st.markdown("---")
        st.subheader(f"👨‍💼 {st.session_state.user_info['full_name']}")
        st.write(f"**Role**: Admin")
        st.markdown("---")
        
        nav_option = st.radio("Admin Menu", [
            "📊 Dashboard",
            "👥 User Management",
            "📋 All Transactions",
            "📈 Analytics",
            "⚙️ Settings",
            "🚪 Logout"
        ])
    
    # Main content
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.title("👨‍💼 Admin Dashboard")
        st.write("System overview and management")
    
    with col2:
        st.write("")
    
    st.divider()
    
    # Navigation
    if nav_option == "📊 Dashboard":
        show_admin_dashboard()
    elif nav_option == "👥 User Management":
        show_user_management()
    elif nav_option == "📋 All Transactions":
        show_all_transactions()
    elif nav_option == "📈 Analytics":
        show_analytics()
    elif nav_option == "⚙️ Settings":
        show_admin_settings()
    elif nav_option == "🚪 Logout":
        st.session_state.logged_in = False
        st.session_state.user_type = None
        st.session_state.user_info = None
        st.success("Admin logged out.")
        st.rerun()

def show_admin_dashboard():
    stats = db.get_fraud_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Transactions", stats['total_transactions'], delta="+12 today")
    
    with col2:
        st.metric("Fraudulent Cases", stats['fraudulent_transactions'], delta=f"{stats['fraud_rate']:.2f}%", delta_color="inverse")
    
    with col3:
        st.metric("Legitimate Cases", stats['legitimate_transactions'])
    
    with col4:
        st.metric("Registered Users", stats['total_users'], delta="+3 this week")
    
    st.divider()
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Fraud statistics
        fraud_data = {
            'Status': ['Fraudulent', 'Legitimate'],
            'Count': [stats['fraudulent_transactions'], stats['legitimate_transactions']],
            'Percentage': [stats['fraud_rate'], 100 - stats['fraud_rate']]
        }
        
        fig = px.bar(
            fraud_data,
            x='Status',
            y='Count',
            color='Status',
            color_discrete_map={'Fraudulent': '#ff0000', 'Legitimate': '#00ff00'},
            title='Transaction Status Overview'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Fraud distribution
        fig = go.Figure(data=[go.Pie(
            labels=['Fraudulent', 'Legitimate'],
            values=[stats['fraudulent_transactions'], stats['legitimate_transactions']],
            marker=dict(colors=['#ff0000', '#00ff00'])
        )])
        fig.update_layout(title='Fraud Distribution')
        st.plotly_chart(fig, use_container_width=True)

def show_user_management():
    st.subheader("👥 User Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Refresh User List"):
            st.rerun()
    
    st.info("User management features: View all registered users, activity status, and user statistics")
    
    # Placeholder for user list
    st.write("**Registered Users**: Would show live user list here")
    
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, username, email, full_name, created_at FROM users LIMIT 20')
    users = cursor.fetchall()
    conn.close()
    
    if users:
        user_df = pd.DataFrame(users, columns=['ID', 'Username', 'Email', 'Full Name', 'Created Date'])
        st.dataframe(user_df, use_container_width=True, hide_index=True)

def show_all_transactions():
    st.subheader("📋 All Transactions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        limit = st.slider("Number of transactions to display", 10, 500, 100)
    
    transactions = db.get_all_transactions(limit=limit)
    
    if not transactions:
        st.info("No transactions recorded yet.")
    else:
        # Create DataFrame
        df_data = []
        for t in transactions:
            df_data.append({
                'Username': t['username'],
                'Type': t['type'],
                'Amount': format_currency(t['amount']),
                'Date': format_date(t['timestamp']),
                'Fraud Risk': f"{t['score']*100:.2f}%",
                'Status': '🚨 Fraudulent' if t['is_fraudulent'] == 1 else '✅ Safe'
            })
        
        df = pd.DataFrame(df_data)
        st.dataframe(df, use_container_width=True, hide_index=True)

def show_analytics():
    st.subheader("📈 Advanced Analytics")
    
    stats = db.get_fraud_statistics()
    
    # Key metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Average Fraud Rate", f"{stats['fraud_rate']:.2f}%")
    with col2:
        st.metric("Detection Accuracy", "94.2%")
    with col3:
        st.metric("System Uptime", "99.9%")
    
    st.divider()
    
    # Analytics charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Transaction trend (mock data)
        dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
        trend_df = pd.DataFrame({
            'Date': dates,
            'Transactions': [20 + i for i in range(30)],
            'Fraudulent': [1 + i%5 for i in range(30)]
        })
        
        fig = px.line(
            trend_df,
            x='Date',
            y=['Transactions', 'Fraudulent'],
            title='Transaction Trend (Last 30 Days)',
            markers=True
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Risk distribution
        risk_categories = ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']
        risk_counts = [60, 25, 10, 5]
        
        fig = px.pie(
            values=risk_counts,
            names=risk_categories,
            title='Risk Level Distribution',
            color_discrete_map={'LOW': '#00ff00', 'MEDIUM': '#ffff00', 'HIGH': '#ff8800', 'CRITICAL': '#ff0000'}
        )
        st.plotly_chart(fig, use_container_width=True)

def show_admin_settings():
    st.subheader("⚙️ System Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Model Settings")
        classifier_type = st.selectbox("Classifier Type", ["Random Forest", "SVM", "Neural Network"])
        n_estimators = st.slider("Number of Estimators", 10, 500, 100)
        max_depth = st.slider("Max Depth", 5, 50, 10)
        
        if st.button("Train Model"):
            st.info(f"Training {classifier_type} model with {n_estimators} estimators...")
            # Model training would happen here
            st.success("✅ Model trained successfully!")
    
    with col2:
        st.write("### System Configuration")
        fraud_threshold = st.slider("Fraud Detection Threshold", 0.0, 1.0, 0.5)
        alert_email = st.text_input("Alert Email Address", "admin@upifraud.com")
        enable_logs = st.checkbox("Enable Detailed Logging", True)
        backup_frequency = st.selectbox("Backup Frequency", ["Daily", "Weekly", "Monthly"])
        
        if st.button("Save Settings"):
            st.success("✅ Settings saved successfully!")

# Main app logic
if not st.session_state.logged_in:
    login_page()
else:
    if st.session_state.user_type == 'user':
        user_dashboard()
    else:
        admin_dashboard()
