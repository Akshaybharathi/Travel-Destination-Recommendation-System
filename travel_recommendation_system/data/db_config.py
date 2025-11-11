import mysql.connector
from mysql.connector import Error

class DatabaseConfig:
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'database': 'travel_recommenation_db',
            'user': 'root',
            'password': 'Akshay Bharathi@2007'  # Change this to your MySQL password
        }
    
    def get_connection(self):
        try:
            connection = mysql.connector.connect(**self.config)
            return connection
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return None
    
    def create_database(self):
        try:
            connection = mysql.connector.connect(
                host=self.config['host'],
                user=self.config['user'],
                password=self.config['password']
            )
            cursor = connection.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.config['database']}")
            connection.commit()
            cursor.close()
            connection.close()
            print(f"Database '{self.config['database']}' created successfully")
        except Error as e:
            print(f"Error creating database: {e}")

db_config = DatabaseConfig()