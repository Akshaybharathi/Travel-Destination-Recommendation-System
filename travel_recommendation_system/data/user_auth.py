import mysql.connector
from mysql.connector import Error
import hashlib
from datetime import datetime
from data.db_config import db_config

class UserAuth:
    def __init__(self):
        self.init_database()
    
    def init_database(self):
        db_config.create_database()
        conn = db_config.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                name VARCHAR(255) NOT NULL,
                location VARCHAR(255),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # User favorites table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_favorites (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                destination_name VARCHAR(255),
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # User search history
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_search_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                search_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, email, password, name, location=None):
        conn = db_config.get_connection()
        if not conn:
            return None
        
        cursor = conn.cursor()
        
        try:
            password_hash = self.hash_password(password)
            cursor.execute('''
                INSERT INTO users (email, password_hash, name, location)
                VALUES (%s, %s, %s, %s)
            ''', (email, password_hash, name, location))
            
            user_id = cursor.lastrowid
            conn.commit()
            cursor.close()
            conn.close()
            return user_id
        except Error:
            cursor.close()
            conn.close()
            return None
    
    def login_user(self, email, password):
        conn = db_config.get_connection()
        if not conn:
            return None
        
        cursor = conn.cursor()
        
        password_hash = self.hash_password(password)
        cursor.execute('''
            SELECT id, name, location FROM users 
            WHERE email = %s AND password_hash = %s
        ''', (email, password_hash))
        
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if user:
            return {'id': user[0], 'name': user[1], 'location': user[2], 'email': email}
        return None
    
    def add_favorite(self, user_id, destination_name):
        conn = db_config.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT IGNORE INTO user_favorites (user_id, destination_name)
            VALUES (%s, %s)
        ''', (user_id, destination_name))
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def get_favorites(self, user_id):
        conn = db_config.get_connection()
        if not conn:
            return []
        
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT destination_name, added_at FROM user_favorites 
            WHERE user_id = %s ORDER BY added_at DESC
        ''', (user_id,))
        
        favorites = cursor.fetchall()
        cursor.close()
        conn.close()
        return favorites
    
    def save_search_history(self, user_id, search_data):
        conn = db_config.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        import json
        cursor.execute('''
            INSERT INTO user_search_history (user_id, search_data)
            VALUES (%s, %s)
        ''', (user_id, json.dumps(search_data)))
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def get_search_history(self, user_id, limit=10):
        conn = db_config.get_connection()
        if not conn:
            return []
        
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT search_data, created_at FROM user_search_history 
            WHERE user_id = %s ORDER BY created_at DESC LIMIT %s
        ''', (user_id, limit))
        
        history = cursor.fetchall()
        cursor.close()
        conn.close()
        
        import json
        return [(json.loads(search[0]), search[1]) for search in history]

user_auth = UserAuth()