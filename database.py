"""
Database setup and operations for UPI Fraud Detection System
"""
import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict, Tuple
import hashlib

DATABASE_FILE = "upi_fraud_detection.db"

def get_connection():
    """Create and return a database connection"""
    return sqlite3.connect(DATABASE_FILE)

def init_database():
    """Initialize the database with required tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    ''')
    
    # Create admins table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    ''')
    
    # Create transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            transaction_type TEXT NOT NULL,
            amount REAL NOT NULL,
            old_balance REAL NOT NULL,
            new_balance REAL NOT NULL,
            is_fraudulent INTEGER DEFAULT 0,
            prediction_score REAL DEFAULT 0.0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    # Create analytics table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_transactions INTEGER DEFAULT 0,
            fraudulent_transactions INTEGER DEFAULT 0,
            legitimate_transactions INTEGER DEFAULT 0,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def hash_password(password: str) -> str:
    """Hash a password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, password_hash: str) -> bool:
    """Verify a password against its hash"""
    return hash_password(password) == password_hash

# User Functions
def create_user(username: str, email: str, password: str, full_name: str) -> Tuple[bool, str]:
    """Create a new user account"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Check if user already exists
        cursor.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email))
        if cursor.fetchone():
            return False, "Username or email already exists"
        
        password_hash = hash_password(password)
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, full_name)
            VALUES (?, ?, ?, ?)
        ''', (username, email, password_hash, full_name))
        
        conn.commit()
        conn.close()
        return True, "User created successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"

def authenticate_user(username: str, password: str) -> Tuple[bool, Optional[Dict]]:
    """Authenticate a user"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, username, email, full_name FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            return False, None
        
        # Get password hash
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT password_hash FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        conn.close()
        
        if result and verify_password(password, result[0]):
            return True, {
                'id': user[0],
                'username': user[1],
                'email': user[2],
                'full_name': user[3],
                'type': 'user'
            }
        return False, None
    except Exception as e:
        return False, None

# Admin Functions
def create_admin(username: str, email: str, password: str, full_name: str) -> Tuple[bool, str]:
    """Create a new admin account"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id FROM admins WHERE username = ? OR email = ?', (username, email))
        if cursor.fetchone():
            return False, "Admin username or email already exists"
        
        password_hash = hash_password(password)
        cursor.execute('''
            INSERT INTO admins (username, email, password_hash, full_name)
            VALUES (?, ?, ?, ?)
        ''', (username, email, password_hash, full_name))
        
        conn.commit()
        conn.close()
        return True, "Admin created successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"

def authenticate_admin(username: str, password: str) -> Tuple[bool, Optional[Dict]]:
    """Authenticate an admin"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, username, email, full_name, password_hash FROM admins WHERE username = ?', (username,))
        admin = cursor.fetchone()
        conn.close()
        
        if not admin:
            return False, None
        
        if verify_password(password, admin[4]):
            return True, {
                'id': admin[0],
                'username': admin[1],
                'email': admin[2],
                'full_name': admin[3],
                'type': 'admin'
            }
        return False, None
    except Exception as e:
        return False, None

# Transaction Functions
def save_transaction(username: str, user_id: int, transaction_type: str, amount: float,
                    old_balance: float, new_balance: float, is_fraudulent: int,
                    prediction_score: float = 0.0) -> Tuple[bool, str]:
    """Save a transaction to the database"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO transactions (user_id, username, transaction_type, amount, 
                                      old_balance, new_balance, is_fraudulent, prediction_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, username, transaction_type, amount, old_balance, new_balance,
              is_fraudulent, prediction_score))
        
        conn.commit()
        conn.close()
        return True, "Transaction saved successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"

def get_user_transactions(user_id: int, limit: int = 50) -> List[Dict]:
    """Get all transactions for a specific user"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, username, transaction_type, amount, old_balance, new_balance,
                   is_fraudulent, prediction_score, created_at
            FROM transactions WHERE user_id = ? ORDER BY created_at DESC LIMIT ?
        ''', (user_id, limit))
        
        transactions = cursor.fetchall()
        conn.close()
        
        result = []
        for trans in transactions:
            result.append({
                'id': trans[0],
                'username': trans[1],
                'type': trans[2],
                'amount': trans[3],
                'old_balance': trans[4],
                'new_balance': trans[5],
                'is_fraudulent': trans[6],
                'score': trans[7],
                'timestamp': trans[8]
            })
        return result
    except Exception as e:
        return []

def get_all_transactions(limit: int = 100) -> List[Dict]:
    """Get all transactions (for admin)"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, username, transaction_type, amount, old_balance, new_balance,
                   is_fraudulent, prediction_score, created_at
            FROM transactions ORDER BY created_at DESC LIMIT ?
        ''', (limit,))
        
        transactions = cursor.fetchall()
        conn.close()
        
        result = []
        for trans in transactions:
            result.append({
                'id': trans[0],
                'username': trans[1],
                'type': trans[2],
                'amount': trans[3],
                'old_balance': trans[4],
                'new_balance': trans[5],
                'is_fraudulent': trans[6],
                'score': trans[7],
                'timestamp': trans[8]
            })
        return result
    except Exception as e:
        return []

def get_fraud_statistics() -> Dict:
    """Get fraud detection statistics"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM transactions')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_fraudulent = 1')
        fraudulent = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM transactions WHERE is_fraudulent = 0')
        legitimate = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total_transactions': total,
            'fraudulent_transactions': fraudulent,
            'legitimate_transactions': legitimate,
            'fraud_rate': (fraudulent / total * 100) if total > 0 else 0,
            'total_users': total_users
        }
    except Exception as e:
        return {
            'total_transactions': 0,
            'fraudulent_transactions': 0,
            'legitimate_transactions': 0,
            'fraud_rate': 0,
            'total_users': 0
        }

# Initialize database when module is imported
if not os.path.exists(DATABASE_FILE):
    init_database()
