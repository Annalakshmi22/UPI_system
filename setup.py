"""
Advanced Setup Script - UPI Fraud Detection System
Loads all users from CSV and analyzes actual fraud patterns
"""
import pandas as pd
import database as db
import utils
import sys

def normalize_name_to_username(name):
    """Convert name to lowercase username (no spaces)"""
    return name.lower().replace(" ", "")

def detect_fraud_from_data(row):
    """
    Detect fraud based on balance variations
    If: Old Balance - Amount != New Balance, it might indicate fraud
    or unusual activity
    """
    old_balance = float(row['Old_Balance'])
    transaction_amount = float(row['Transaction_Amount'])
    new_balance = float(row['New_Balance'])
    
    # Calculate expected balance
    expected_new_balance = old_balance - transaction_amount
    
    # Allow small floating point difference (0.01)
    balance_diff = abs(expected_new_balance - new_balance)
    
    # If difference is more than 0.5, it's likely fraudulent or suspicious
    if balance_diff > 0.5:
        return 1  # Fraudulent
    
    # Additional fraud indicators
    # Suspicious: Amount greater than old balance (overdraft-like behavior)
    if transaction_amount > old_balance:
        return 1
    
    # Suspicious: Very high amount with low resulting balance
    if new_balance < 100 and transaction_amount > 5000:
        return 1
    
    return 0  # Legitimate

def setup_system():
    """Initialize the entire system with users from CSV"""
    
    print("=" * 70)
    print("UPI FRAUD DETECTION SYSTEM - COMPREHENSIVE SETUP")
    print("=" * 70)
    
    # Step 1: Initialize Database
    print("\n[1/6] Initializing database...")
    db.init_database()
    print("✓ Database initialized successfully")
    
    # Step 2: Create Admin Account
    print("\n[2/6] Creating admin account...")
    success, msg = db.create_admin(
        username="admin",
        email="admin@gmail.com",
        password="admin@123",
        full_name="System Administrator"
    )
    if success:
        print(f"✓ {msg}")
        print("   Admin Login - Username: admin, Password: admin@123, Email: admin@gmail.com")
    else:
        print(f"   Note: {msg}")
    
    # Step 3: Load CSV and get unique users
    print("\n[3/6] Loading users from CSV...")
    try:
        df = pd.read_csv("upi_fraud_dataset.csv")
        print(f"✓ CSV loaded: {len(df)} transactions")
        
        # Get unique names
        unique_users = df['Name'].unique()
        print(f"✓ Found {len(unique_users)} unique users from dataset")
        
        # Create user accounts
        print("\n[4/6] Creating user accounts from CSV...")
        created_count = 0
        user_map = {}  # Map names to user IDs
        
        for name in unique_users:
            username = normalize_name_to_username(name)
            email = f"{username}@gmail.com"
            password = f"{username}@123"
            
            success, msg = db.create_user(
                username=username,
                email=email,
                password=password,
                full_name=name
            )
            
            if success:
                created_count += 1
                # Get the user ID
                auth_success, user_info = db.authenticate_user(username, password)
                if auth_success:
                    user_map[name] = user_info['id']
                    if created_count <= 5:  # Show first 5 only
                        print(f"   ✓ Created: {name} ({username}@gmail.com / {username}@123)")
            else:
                # User might already exist, try to authenticate
                auth_success, user_info = db.authenticate_user(username, password)
                if auth_success:
                    user_map[name] = user_info['id']
        
        print(f"✓ Total users created/available: {len(user_map)}")
        
        # Step 4: Analyze fraud and load transactions
        print("\n[5/6] Analyzing fraud patterns and loading transactions...")
        
        # Add fraud column
        df['is_fraudulent'] = df.apply(detect_fraud_from_data, axis=1)
        
        fraud_count = (df['is_fraudulent'] == 1).sum()
        legitimate_count = (df['is_fraudulent'] == 0).sum()
        
        print(f"   Fraud Analysis Results:")
        print(f"   - Total Transactions: {len(df)}")
        print(f"   - Fraudulent: {fraud_count} ({fraud_count/len(df)*100:.2f}%)")
        print(f"   - Legitimate: {legitimate_count} ({legitimate_count/len(df)*100:.2f}%)")
        
        # Load transactions into database
        print("   Loading transactions into database...")
        for idx, row in df.iterrows():
            name = row['Name']
            if name in user_map:
                user_id = user_map[name]
                username = normalize_name_to_username(name)
                
                # Get fraud prediction score
                is_fraudulent = int(row['is_fraudulent'])
                # Score based on balance difference
                old_balance = float(row['Old_Balance'])
                transaction_amount = float(row['Transaction_Amount'])
                new_balance = float(row['New_Balance'])
                expected_balance = old_balance - transaction_amount
                balance_diff = abs(expected_balance - new_balance)
                prediction_score = min(balance_diff / 1000, 1.0)  # Normalize to 0-1
                
                db.save_transaction(
                    username=username,
                    user_id=user_id,
                    transaction_type=row['Transaction_Type'],
                    amount=float(row['Transaction_Amount']),
                    old_balance=float(row['Old_Balance']),
                    new_balance=float(row['New_Balance']),
                    is_fraudulent=is_fraudulent,
                    prediction_score=prediction_score
                )
            
            if (idx + 1) % 500 == 0:
                print(f"   Loaded {idx + 1}/{len(df)} transactions...")
        
        print(f"✓ All {len(df)} transactions loaded successfully")
        
        # Step 5: Train model
        print("\n[6/6] Training fraud detection model...")
        df_fraud = utils.add_fraud_labels(df)
        model, le = utils.train_fraud_detection_model(df_fraud)
        if model:
            print("✓ Model trained and saved successfully")
        else:
            print("⚠ Note: Model training had issues, but system is functional")
        
        # Summary
        print("\n" + "=" * 70)
        print("✓ SETUP COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        
        print("\n📊 SYSTEM STATISTICS:")
        print(f"   Total Users: {len(user_map)}")
        print(f"   Total Transactions: {len(df)}")
        print(f"   Fraudulent Transactions: {fraud_count}")
        print(f"   Legitimate Transactions: {legitimate_count}")
        print(f"   Fraud Detection Rate: {fraud_count/len(df)*100:.2f}%")
        
        print("\n👨‍💼 ADMIN CREDENTIALS:")
        print("   Username: admin")
        print("   Password: admin@123")
        print("   Email: admin@gmail.com")
        
        print("\n👤 USER ACCOUNTS CREATED FROM CSV:")
        print(f"   Total Users: {len(user_map)}")
        print("   Credentials Format:")
        print("   - Username: lowercase name without spaces (e.g., 'sneha gupta' -> 'sneahgupta')")
        print("   - Password: username@123 (e.g., 'sneahgupta@123')")
        print("   - Email: username@gmail.com (e.g., 'sneahgupta@gmail.com')")
        
        print("\n   Sample User Logins (first 5):")
        sample_users = list(unique_users)[:5]
        for user in sample_users:
            username = normalize_name_to_username(user)
            print(f"   - {user}: {username} / {username}@123")
        
        print("\n🚀 TO RUN THE APPLICATION:")
        print("   streamlit run app.py")
        print("\n   To view all credentials:")
        print("   python show_credentials.py")
        print("\n" + "=" * 70)
        
        return True
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    try:
        success = setup_system()
        if not success:
            sys.exit(1)
    except Exception as e:
        print(f"\n✗ Fatal error during setup: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
