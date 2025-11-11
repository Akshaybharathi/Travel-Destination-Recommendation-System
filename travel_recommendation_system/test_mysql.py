#!/usr/bin/env python3
"""
Test MySQL connection and create a test user
"""

from data.db_config import db_config
from data.user_auth import user_auth

def test_connection():
    print("Testing MySQL connection...")
    
    # Test connection
    conn = db_config.get_connection()
    if conn:
        print("✓ MySQL connection successful!")
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        print(f"MySQL version: {version[0]}")
        cursor.close()
        conn.close()
    else:
        print("✗ MySQL connection failed!")
        return False
    
    # Test user registration
    print("\nTesting user registration...")
    try:
        user_id = user_auth.register_user(
            email="test@example.com",
            password="test123",
            name="Test User",
            location="Mumbai"
        )
        if user_id:
            print(f"✓ Test user created with ID: {user_id}")
        else:
            print("✗ User registration failed (user might already exist)")
    except Exception as e:
        print(f"✗ Registration error: {e}")
    
    # Test user login
    print("\nTesting user login...")
    try:
        user = user_auth.login_user("test@example.com", "test123")
        if user:
            print(f"✓ Login successful: {user}")
        else:
            print("✗ Login failed")
    except Exception as e:
        print(f"✗ Login error: {e}")
    
    return True

if __name__ == "__main__":
    test_connection()