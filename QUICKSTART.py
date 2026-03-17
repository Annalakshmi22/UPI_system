"""
QUICK START GUIDE - UPI FRAUD DETECTION SYSTEM
===============================================
"""

# STEP 1: INSTALL DEPENDENCIES
# =============================
# Open Command Prompt in your project directory and run:
# pip install -r requirements.txt


# STEP 2: INITIALIZE SYSTEM
# ==========================
# Run the setup script to create database and train model:
# python setup.py
# 
# This will:
# - Create SQLite database (upi_fraud_detection.db)
# - Create admin account: admin / admin123
# - Create sample users
# - Train ML model
# - Load sample transactions


# STEP 3: RUN THE APPLICATION
# ============================
# Start Streamlit app:
# streamlit run app.py
# 
# Browser will open at: http://localhost:8501


# DEFAULT LOGIN CREDENTIALS
# ==========================

# ADMIN LOGIN
# -----------
# Type: Admin
# Username: admin
# Password: admin123

# SAMPLE USER LOGIN
# -----------------
# Type: User
# Username: john_doe
# Password: password123
# OR
# Username: jane_smith
# Password: password123
# OR
# Username: rajesh_kumar
# Password: password123


# MAIN FEATURES
# ==============

# USER DASHBOARD
# - Home: View transaction statistics and charts
# - Predict Transaction: Analyze any transaction for fraud
# - Transaction History: View all your analyzed transactions
# - Help & Info: Learn how fraud detection works


# ADMIN DASHBOARD
# - Dashboard: System-wide fraud statistics
# - User Management: Manage all registered users
# - All Transactions: View all system transactions
# - Analytics: Advanced fraud trend analysis
# - Settings: Configure ML model parameters


# DATABASE STRUCTURE
# ===================
# Tables Created:
# 1. users - Store user accounts
# 2. admins - Store admin accounts
# 3. transactions - Store transaction history
# 4. analytics - Store system statistics


# FILES CREATED
# ==============
# ✓ app.py - Main Streamlit application
# ✓ database.py - SQLite database operations
# ✓ utils.py - ML model and utility functions
# ✓ setup.py - Initial setup script
# ✓ requirements.txt - Python dependencies
# ✓ README.md - Full documentation
# ✓ upi_fraud_detection.db - SQLite database (after setup)
# ✓ fraud_detection_model.pkl - Trained ML model (after setup)
# ✓ label_encoder.pkl - Encoder file (after setup)


# TROUBLESHOOTING
# ================

# Issue: "No module named 'streamlit'"
# Fix: pip install -r requirements.txt

# Issue: "upi_fraud_detection.db not found"
# Fix: python setup.py

# Issue: "Port 8501 already in use"
# Fix: streamlit run app.py --server.port 8502

# Issue: "CSV file not found" during setup
# Make sure upi_fraud_dataset.csv is in the same directory


# CRIME SCENARIOS DETECTED
# ==========================
# ✓ High amount with low balance
# ✓ Unusual transaction type combinations
# ✓ Rapid balance changes
# ✓ Multiple transfers in short time
# ✓ Out-of-pattern transactions


# RISK INDICATORS
# ================
# 🟢 LOW RISK     (0-40%) - Transaction appears legitimate
# 🟡 MEDIUM RISK  (40-60%) - Some unusual patterns detected
# 🟠 HIGH RISK    (60-80%) - Multiple fraud indicators present
# 🔴 CRITICAL     (80-100%) - Strong fraud probability


# NEXT STEPS
# ===========
# 1. Install dependencies: pip install -r requirements.txt
# 2. Run setup: python setup.py
# 3. Start app: streamlit run app.py
# 4. Open browser and login
# 5. Try predicting transactions
# 6. Check transaction history


# SUPPORT
# ========
# Email: support@upifraud.com
# Phone: +91-1800-FRAUD-HELP
# Website: www.upifraud.com

print(__doc__)
