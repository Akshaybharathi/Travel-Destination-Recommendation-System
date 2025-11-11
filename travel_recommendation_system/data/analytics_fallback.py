import sqlite3
import pandas as pd
import os
from datetime import datetime
import json

class AnalyticsFallback:
    def __init__(self):
        self.db_path = 'data/analytics_fallback.db'
        self.init_database()
    
    def init_database(self):
        os.makedirs('data', exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # User searches table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_searches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                life_situation TEXT,
                mood TEXT,
                budget_range TEXT,
                season TEXT,
                climate TEXT,
                location_type TEXT,
                results_count INTEGER
            )
        ''')
        
        # User interactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                search_id INTEGER,
                destination_name TEXT,
                match_score INTEGER,
                clicked BOOLEAN DEFAULT 0,
                rated INTEGER DEFAULT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (search_id) REFERENCES user_searches (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def log_search(self, search_data, results_count):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO user_searches 
            (life_situation, mood, budget_range, season, climate, location_type, results_count)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            search_data['life_situation'],
            search_data['mood'],
            search_data['budget_range'],
            search_data['season'],
            search_data['climate'],
            search_data['location_type'],
            results_count
        ))
        
        search_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return search_id
    
    def log_interaction(self, search_id, destination_name, match_score, clicked=False):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO user_interactions 
            (search_id, destination_name, match_score, clicked)
            VALUES (?, ?, ?, ?)
        ''', (search_id, destination_name, match_score, clicked))
        
        conn.commit()
        conn.close()
    
    def get_popular_destinations(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        try:
            df = pd.read_sql_query('''
                SELECT destination_name, COUNT(*) as search_count,
                       AVG(match_score) as avg_match_score
                FROM user_interactions
                GROUP BY destination_name
                ORDER BY search_count DESC
                LIMIT ?
            ''', conn, params=(limit,))
        except:
            df = pd.DataFrame(columns=['destination_name', 'search_count', 'avg_match_score'])
        conn.close()
        return df
    
    def get_mood_trends(self):
        conn = sqlite3.connect(self.db_path)
        try:
            df = pd.read_sql_query('''
                SELECT mood, COUNT(*) as count
                FROM user_searches
                GROUP BY mood
                ORDER BY count DESC
            ''', conn)
        except:
            df = pd.DataFrame(columns=['mood', 'count'])
        conn.close()
        return df
    
    def get_budget_distribution(self):
        conn = sqlite3.connect(self.db_path)
        try:
            df = pd.read_sql_query('''
                SELECT budget_range, COUNT(*) as count
                FROM user_searches
                GROUP BY budget_range
                ORDER BY count DESC
            ''', conn)
        except:
            df = pd.DataFrame(columns=['budget_range', 'count'])
        conn.close()
        return df
    
    def get_seasonal_trends(self):
        conn = sqlite3.connect(self.db_path)
        try:
            df = pd.read_sql_query('''
                SELECT season, COUNT(*) as count
                FROM user_searches
                GROUP BY season
                ORDER BY count DESC
            ''', conn)
        except:
            df = pd.DataFrame(columns=['season', 'count'])
        conn.close()
        return df

analytics_fallback = AnalyticsFallback()