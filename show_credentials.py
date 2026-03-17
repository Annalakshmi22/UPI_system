"""
Display User Credentials for UPI Fraud Detection System
Run this script to display all created user credentials
"""
import database as db

def display_credentials():
    """Display all user credentials from database"""
    
    print("=" * 70)
    print("UPI FRAUD DETECTION SYSTEM - USER CREDENTIALS")
    print("=" * 70)
    
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        
        # Get all users
        cursor.execute('SELECT id, username, email, full_name FROM users ORDER BY id')
        users = cursor.fetchall()
        
        # Get admin
        cursor.execute('SELECT id, username, email, full_name FROM admins LIMIT 1')
        admin = cursor.fetchone()
        
        conn.close()
        
        if admin:
            print("\n👨‍💼 ADMIN ACCOUNT:")
            print(f"  Full Name: {admin[3]}")
            print(f"  Username: {admin[1]}")
            print(f"  Email: {admin[2]}")
            print(f"  Password: admin@123")
        
        print(f"\n👤 USER ACCOUNTS ({len(users)} total):")
        print("-" * 70)
        
        for user in users:
            username = user[1]
            password = f"{username}@123"
            print(f"\n  Full Name: {user[3]}")
            print(f"  Username: {username}")
            print(f"  Email: {user[2]}")
            print(f"  Password: {password}")
        
        print("\n" + "=" * 70)
        print(f"Total Users: {len(users)}")
        print("=" * 70)
        
        # Get transaction statistics
        cursor = db.get_connection().cursor()
        cursor.execute('SELECT COUNT(*) FROM transactions')
        total_trans = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_fraudulent = 1')
        fraud_trans = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_fraudulent = 0')
        legit_trans = cursor.fetchone()[0]
        
        print("\n📊 TRANSACTION STATISTICS:")
        print(f"  Total Transactions: {total_trans}")
        print(f"  Fraudulent: {fraud_trans} ({fraud_trans/total_trans*100:.2f}% if total > 0 else 0)")
        print(f"  Legitimate: {legit_trans}")
        print("\n" + "=" * 70)
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    display_credentials()
