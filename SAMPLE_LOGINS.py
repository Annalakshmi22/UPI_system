"""
SAMPLE LOGIN CREDENTIALS FOR TESTING
====================================

All users from your Excel sheet can login!
Format: username (lowercase name without spaces) / password (username@123)

ADMIN LOGIN (for managing system):
==================================
Type: Admin
Username: admin
Password: admin@123
Email: admin@gmail.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SAMPLE USER LOGINS (from your Excel):
======================================

Type: User

USER 1:
Name from Excel: Sneha Gupta
Username: snehagupta
Password: snehagupta@123
Email: snehagupta@gmail.com

USER 2:
Name from Excel: Karthik Bose
Username: karthikbose
Password: karthikbose@123
Email: karthikbose@gmail.com

USER 3:
Name from Excel: Sneha Reddy
Username: snehareddy
Password: snehareddy@123
Email: snehareddy@gmail.com

USER 4:
Name from Excel: Rohit Mishra
Username: rohitmishra
Password: rohitmishra@123
Email: rohitmishra@gmail.com

USER 5:
Name from Excel: Sai Das
Username: saidas
Password: saidas@123
Email: saidas@gmail.com

USER 6:
Name from Excel: Karthik Agarwal
Username: karthikagarwal
Password: karthikagarwal@123
Email: karthikagarwal@gmail.com

USER 7:
Name from Excel: Isha Gupta
Username: ishagupta
Password: ishagupta@123
Email: ishagupta@gmail.com

USER 8:
Name from Excel: Kavya Mishra
Username: kavyamishra
Password: kavyamishra@123
Email: kavyamishra@gmail.com

USER 9:
Name from Excel: Kavya Bose
Username: kavyabose
Password: kavyabose@123
Email: kavyabose@gmail.com

USER 10:
Name from Excel: Meera Joshi
Username: meerajoshi
Password: meerajoshi@123
Email: meerajoshi@gmail.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

TOTAL USERS AVAILABLE: 400
(All 400 people from your Excel sheet can login)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

HOW TO CREATE USERNAME FROM NAME:
=================================

Rule: Remove spaces and convert to lowercase

Examples:
  Sneha Gupta      →  snehagupta
  Karthik Bose     →  karthikbose
  John Smith       →  johnsmith
  Mary Jane Clark  →  maryjaneclark

Password: Always [username]@123
Email: Always [username]@gmail.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

LOGIN STEPS:
============

1. Go to http://localhost:8501 (after 'streamlit run app.py')

2. Select Login Type:
   - Admin (for system management)
   - User (for regular users)

3. Enter Username and Password

4. Click Login

5. Explore the dashboard!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ADMIN VS USER VIEW:
===================

ADMIN Can:
✓ See all transactions (3,000)
✓ Manage users
✓ View analytics
✓ Configure system

USER Can:
✓ See only their transactions
✓ Analyze transactions
✓ View personal statistics
✓ Download CSV

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

FRAUD DETECTION DEMO:
====================

After login, go to "Predict Transaction" (User)
or "All Transactions" (Admin)

Sample Transaction to Test:
Transaction Type: PAYMENT
Amount: ₹10,000
Old Balance: ₹50,000
New Balance: ₹40,000  ← LEGITIMATE (50,000 - 10,000 = 40,000)

Fraudulent Example:
Transaction Type: TRANSFER
Amount: ₹10,000
Old Balance: ₹50,000
New Balance: ₹35,000  ← FRAUD! (50,000 - 10,000 ≠ 35,000)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

NOTES:
======

1. All passwords are in format: username@123
2. All emails are in format: username@gmail.com
3. Total 400 users from Excel + 1 Admin
4. All 3,000 transactions already loaded
5. Fraud analysis already completed
"""

print(__doc__)
