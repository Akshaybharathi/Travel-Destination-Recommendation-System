#!/usr/bin/env python3
"""
MySQL Setup Script for Travel Recommendation System
Run this script to initialize the MySQL database and tables
"""

from data.db_config import db_config
from data.user_auth import UserAuth
from data.analytics import TravelAnalytics

def setup_mysql():
    print("Setting up MySQL database for Travel Recommendation System...")
    
    # Create database
    print("Creating database...")
    db_config.create_database()
    
    # Initialize tables
    print("Creating user authentication tables...")
    user_auth = UserAuth()
    
    print("Creating analytics tables...")
    analytics = TravelAnalytics()
    
    print("MySQL setup completed successfully!")
    print(f"Database: {db_config.config['database']}")
    print(f"Host: {db_config.config['host']}")
    print("\nTables created:")
    print("- users")
    print("- user_favorites") 
    print("- user_search_history")
    print("- user_searches")
    print("- user_interactions")

if __name__ == "__main__":
    setup_mysql()