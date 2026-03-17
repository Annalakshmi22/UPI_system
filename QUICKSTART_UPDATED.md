"""
QUICK START GUIDE - UPI FRAUD DETECTION SYSTEM (Updated)
========================================================

SYSTEM FEATURES:

- User login with credentials from Excel sheet
- Each person in Excel gets account: name@gmail.com / name@123
- Admin account to manage the system
- Fraud detection based on balance variations
- All transactions from Excel loaded into database
- Professional UI with dashboard

# INSTALLATION STEPS:

## Step 1: Install Dependencies

Open Command Prompt and run:
pip install -r requirements.txt

## Step 2: Initialize System (creates users from Excel)

Run setup script:
python setup.py

This will:
✓ Create database
✓ Extract all names from upi_fraud_dataset.csv
✓ Create user account for each person
✓ Analyze fraud based on balance variations
✓ Load all transactions into database
✓ Create admin account

## Step 3: View User Credentials

To see all created credentials:
python show_credentials.py

## Step 4: Run the Application

Start Streamlit app:
streamlit run app.py

Browser opens at: http://localhost:8501

# USER CREDENTIALS FORMAT:

Format for all users from Excel:
Username: [lowercase name without spaces]
Password: [username]@123
Email: [username]@gmail.com

Examples:
Sneha Gupta
Username: sneahgupta
Password: sneahgupta@123
Email: sneahgupta@gmail.com

Karthik Bose
Username: karthikbose
Password: karthikbose@123
Email: karthikbose@gmail.com

Admin Account:
Username: admin
Password: admin@123
Email: admin@gmail.com

# FRAUD DETECTION LOGIC:

The system detects fraud by examining:

1. Balance Variations: If (Old Balance - Amount != New Balance), transaction flagged
2. Overdraft: If transaction amount > old balance, flagged as fraud
3. Suspicious Patterns: Large amount with remaining balance < ₹100

Example:
Old Balance: ₹50,000
Transaction Amount: ₹10,000
New Balance: ₹40,000 ✓ LEGITIMATE (50,000 - 10,000 = 40,000)

Old Balance: ₹50,000
Transaction Amount: ₹10,000
New Balance: ₹35,000 ✗ FRAUDULENT (50,000 - 10,000 ≠ 35,000)

# ADMIN FEATURES:

✓ View all transactions
✓ View fraud analytics
✓ Manage all users
✓ Configure fraud detection settings
✓ View system statistics

# USER FEATURES:

✓ View personal transaction history
✓ Analyze transactions for fraud
✓ View personal statistics
✓ Download transaction history as CSV
✓ Check fraud risk levels

# TROUBLESHOOTING:

1. "ModuleNotFoundError: No module named 'streamlit'"
   Fix: pip install -r requirements.txt

2. "FileNotFoundError: upi_fraud_dataset.csv not found"
   Fix: Make sure CSV file is in the same directory as Python files

3. "Database locked"
   Fix: Delete upi_fraud_detection.db and run setup.py again

4. "Port 8501 already in use"
   Fix: streamlit run app.py --server.port 8502

5. No users appear after login
   Fix: python setup.py

6. "CSV has no header" error
   Fix: Make sure CSV has headers: Name,User_ID,Transaction_Type,Transaction_Amount,Old_Balance,New_Balance

# NEXT STEPS:

1. pip install -r requirements.txt (Install dependencies)
2. python setup.py (Initialize system)
3. python show_credentials.py (View credentials)
4. streamlit run app.py (Run application)
5. Login with any user from Excel (Test the system)

# SYSTEM DIAGRAM:

Excel Sheet (CSV)
↓
Read Names & Transactions
↓
Create User Accounts (SQLite)
↓
Load Transactions (Analyze Fraud)
↓
Train ML Model
↓
Streamlit Web App
↓
User/Admin Login → Dashboard → Fraud Detection

# FILES IN PROJECT:

✓ app.py - Main Streamlit application
✓ database.py - SQLite database operations
✓ utils.py - ML model and utilities
✓ setup.py - Initialization script
✓ show_credentials.py - Display user credentials
✓ requirements.txt - Python dependencies
✓ upi_fraud_dataset.csv - Excel data with transactions
✓ upi_fraud_detection.db - SQLite database (created)
✓ fraud_detection_model.pkl - ML model (created)
✓ label_encoder.pkl - ML encoder (created)
✓ README.md - Full documentation

# CONTACT & SUPPORT:

For issues or questions, refer to README.md
"""

print(**doc**)
