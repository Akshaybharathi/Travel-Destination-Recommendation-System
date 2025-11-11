#!/usr/bin/env python3
"""
Create a test user for login
"""

from data.db_fallback import user_auth_fallback

def create_test_user():
    print("Creating test user...")
    
    # Create test user
    user_id = user_auth_fallback.register_user(
        email="test@test.com",
        password="123456",
        name="Test User",
        location="Mumbai"
    )
    
    if user_id:
        print(f"Test user created successfully with ID: {user_id}")
        print("Login credentials:")
        print("Email: test@test.com")
        print("Password: 123456")
    else:
        print("User already exists or registration failed")
    
    # Test login
    user = user_auth_fallback.login_user("test@test.com", "123456")
    if user:
        print(f"Login test successful: {user}")
    else:
        print("Login test failed")

if __name__ == "__main__":
    create_test_user()