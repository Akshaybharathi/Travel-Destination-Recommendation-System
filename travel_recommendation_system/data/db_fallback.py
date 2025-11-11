import sqlite3
import hashlib
from datetime import datetime
import os

class UserAuthFallback:
    def __init__(self):
        self.db_path = 'data/users_fallback.db'
        self.init_database()
    
    def init_database(self):
        # Create data directory if it doesn't exist
        os.makedirs('data', exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                name TEXT NOT NULL,
                location TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # User favorites table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                destination_name TEXT,
                added_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # User search history
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_search_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                search_data TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, email, password, name, location=None):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            password_hash = self.hash_password(password)
            cursor.execute('''
                INSERT INTO users (email, password_hash, name, location)
                VALUES (?, ?, ?, ?)
            ''', (email, password_hash, name, location))
            
            user_id = cursor.lastrowid
            conn.commit()
            conn.close()
            return user_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def login_user(self, email, password):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        password_hash = self.hash_password(password)
        cursor.execute('''
            SELECT id, name, location FROM users 
            WHERE email = ? AND password_hash = ?
        ''', (email, password_hash))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {'id': user[0], 'name': user[1], 'location': user[2], 'email': email}
        return None
    
    def add_favorite(self, user_id, destination_name):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR IGNORE INTO user_favorites (user_id, destination_name)
            VALUES (?, ?)
        ''', (user_id, destination_name))
        
        conn.commit()
        conn.close()
    
    def get_favorites(self, user_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT destination_name, added_at FROM user_favorites 
            WHERE user_id = ? ORDER BY added_at DESC
        ''', (user_id,))
        
        favorites = cursor.fetchall()
        conn.close()
        return favorites
    
    def save_search_history(self, user_id, search_data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        import json
        cursor.execute('''
            INSERT INTO user_search_history (user_id, search_data)
            VALUES (?, ?)
        ''', (user_id, json.dumps(search_data)))
        
        conn.commit()
        conn.close()
    
    def get_search_history(self, user_id, limit=10):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT search_data, created_at FROM user_search_history 
            WHERE user_id = ? ORDER BY created_at DESC LIMIT ?
        ''', (user_id, limit))
        
        history = cursor.fetchall()
        conn.close()
        
        import json
        return [(json.loads(search[0]), search[1]) for search in history]

user_auth_fallback = UserAuthFallback()