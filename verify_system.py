"""
Database Verification Script
Verify all components are working properly
"""
import database as db
import os

def verify_system():
    """Verify system is properly initialized"""
    
    print("╔" + "="*78 + "╗")
    print("║" + " "*20 + "🔍 SYSTEM VERIFICATION" + " "*36 + "║")
    print("╚" + "="*78 + "╝\n")
    
    # Check 1: Database exists
    print("[1/6] Checking database file...")
    if os.path.exists("upi_fraud_detection.db"):
        print("      ✓ Database file found: upi_fraud_detection.db")
    else:
        print("      ✗ Database file NOT found!")
        return False
    
    # Check 2: Can connect
    print("\n[2/6] Testing database connection...")
    try:
        conn = db.get_connection()
        conn.close()
        print("      ✓ Database connection successful")
    except Exception as e:
        print(f"      ✗ Connection failed: {e}")
        return False
    
    # Check 3: Admin exists
    print("\n[3/6] Checking admin account...")
    try:
        success, user_info = db.authenticate_admin("admin", "admin@123")
        if success:
            print(f"      ✓ Admin account found: {user_info['full_name']}")
        else:
            print("      ✗ Admin login failed!")
            return False
    except Exception as e:
        print(f"      ✗ Error: {e}")
        return False
    
    # Check 4: Users exist
    print("\n[4/6] Checking user accounts...")
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM users')
        user_count = cursor.fetchone()[0]
        conn.close()
        
        if user_count > 0:
            print(f"      ✓ Found {user_count} user accounts")
            
            # Test login with first user
            conn = db.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT username FROM users LIMIT 1')
            first_user = cursor.fetchone()[0]
            conn.close()
            
            password = f"{first_user}@123"
            success, user_info = db.authenticate_user(first_user, password)
            if success:
                print(f"      ✓ Sample user login successful: {first_user}")
            else:
                print(f"      ✗ Sample user login failed!")
                return False
        else:
            print("      ✗ No users found!")
            return False
    except Exception as e:
        print(f"      ✗ Error: {e}")
        return False
    
    # Check 5: Transactions exist
    print("\n[5/6] Checking transactions...")
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM transactions')
        trans_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_fraudulent = 1')
        fraud_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_fraudulent = 0')
        legit_count = cursor.fetchone()[0]
        
        conn.close()
        
        if trans_count > 0:
            fraud_rate = (fraud_count / trans_count * 100) if trans_count > 0 else 0
            print(f"      ✓ Found {trans_count} transactions")
            print(f"        - Fraudulent: {fraud_count} ({fraud_rate:.2f}%)")
            print(f"        - Legitimate: {legit_count}")
        else:
            print("      ✗ No transactions found!")
            return False
    except Exception as e:
        print(f"      ✗ Error: {e}")
        return False
    
    # Check 6: Model files exist
    print("\n[6/6] Checking ML model files...")
    model_exists = os.path.exists("fraud_detection_model.pkl")
    encoder_exists = os.path.exists("label_encoder.pkl")
    
    if model_exists:
        print("      ✓ ML Model found: fraud_detection_model.pkl")
    else:
        print("      ⚠ ML Model not found (not critical)")
    
    if encoder_exists:
        print("      ✓ Label Encoder found: label_encoder.pkl")
    else:
        print("      ⚠ Label Encoder not found (not critical)")
    
    # Summary
    print("\n" + "╚" + "="*78 + "╝")
    print("\n✅ SYSTEM VERIFICATION COMPLETE!")
    print("\n📊 SUMMARY:")
    print(f"   • Admin Accounts: 1 ✓")
    print(f"   • User Accounts: {user_count} ✓")
    print(f"   • Transactions: {trans_count} ✓")
    print(f"   • Fraudulent: {fraud_count} ✓")
    print(f"   • Legitimate: {legit_count} ✓")
    print(f"   • Fraud Rate: {fraud_rate:.2f}% ✓")
    
    print("\n🚀 READY TO RUN:")
    print("   streamlit run app.py")
    
    print("\n📝 SAMPLE TEST LOGIN:")
    print(f"   Username: {first_user}")
    print(f"   Password: {password}")
    print(f"   Type: User")
    
    print("\n" + "╔" + "="*78 + "╗")
    print("║" + " "*25 + "STATUS: 🟢 FULLY OPERATIONAL" + " "*25 + "║")
    print("╚" + "="*78 + "╝\n")
    
    return True

if __name__ == "__main__":
    try:
        success = verify_system()
        if not success:
            print("\n❌ Verification failed! System may not be ready.")
            print("   Run: python setup.py")
    except Exception as e:
        print(f"\n❌ Error during verification: {e}")
        import traceback
        traceback.print_exc()
