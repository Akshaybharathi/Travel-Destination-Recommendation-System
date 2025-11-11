import mysql.connector
from mysql.connector import Error
import pandas as pd
import numpy as np
from datetime import datetime
import json
from data.db_config import db_config

class TravelAnalytics:
    def __init__(self):
        self.init_database()
    
    def init_database(self):
        conn = db_config.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        # User searches table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_searches (
                id INT AUTO_INCREMENT PRIMARY KEY,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                life_situation VARCHAR(255),
                mood VARCHAR(255),
                budget_range VARCHAR(255),
                season VARCHAR(255),
                climate VARCHAR(255),
                location_type VARCHAR(255),
                results_count INT
            )
        ''')
        
        # User interactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_interactions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                search_id INT,
                destination_name VARCHAR(255),
                match_score INT,
                clicked BOOLEAN DEFAULT 0,
                rated INT DEFAULT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (search_id) REFERENCES user_searches (id)
            )
        ''')
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def log_search(self, search_data, results_count):
        conn = db_config.get_connection()
        if not conn:
            return None
        
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO user_searches 
            (life_situation, mood, budget_range, season, climate, location_type, results_count)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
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
        cursor.close()
        conn.close()
        return search_id
    
    def log_interaction(self, search_id, destination_name, match_score, clicked=False):
        conn = db_config.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO user_interactions 
            (search_id, destination_name, match_score, clicked)
            VALUES (%s, %s, %s, %s)
        ''', (search_id, destination_name, match_score, clicked))
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def get_popular_destinations(self, limit=10):
        conn = db_config.get_connection()
        if not conn:
            return pd.DataFrame()
        
        df = pd.read_sql_query('''
            SELECT destination_name, COUNT(*) as search_count,
                   AVG(match_score) as avg_match_score
            FROM user_interactions
            GROUP BY destination_name
            ORDER BY search_count DESC
            LIMIT %s
        ''', conn, params=(limit,))
        conn.close()
        return df
    
    def get_mood_trends(self):
        conn = db_config.get_connection()
        if not conn:
            return pd.DataFrame()
        
        df = pd.read_sql_query('''
            SELECT mood, COUNT(*) as count
            FROM user_searches
            GROUP BY mood
            ORDER BY count DESC
        ''', conn)
        conn.close()
        return df
    
    def get_budget_distribution(self):
        conn = db_config.get_connection()
        if not conn:
            return pd.DataFrame()
        
        df = pd.read_sql_query('''
            SELECT budget_range, COUNT(*) as count
            FROM user_searches
            GROUP BY budget_range
            ORDER BY count DESC
        ''', conn)
        conn.close()
        return df
    
    def get_seasonal_trends(self):
        conn = db_config.get_connection()
        if not conn:
            return pd.DataFrame()
        
        df = pd.read_sql_query('''
            SELECT season, COUNT(*) as count
            FROM user_searches
            GROUP BY season
            ORDER BY count DESC
        ''', conn)
        conn.close()
        return df

analytics = TravelAnalytics()