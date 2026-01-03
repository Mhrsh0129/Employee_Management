# Import the MySQL library to connect with database
import mysql.connector
from config import db_config

# This class handles database connection
class Database:
    # This function runs when we create a new Database object
    def __init__(self):
        self.connection = None
        self.cursor = None
    
    # This function connects to MySQL database
    def connect(self):
        try:
            # First connect without database to create it
            temp_connection = mysql.connector.connect(
                host = db_config.DB_HOST,
                user = db_config.DB_USER,
                password = db_config.DB_PASSWORD
            )
            temp_cursor = temp_connection.cursor()
            temp_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_config.DB_NAME}")
            temp_cursor.close()
            temp_connection.close()
            
            # Now connect to the actual database
            self.connection = mysql.connector.connect(
                host = db_config.DB_HOST,
                user = db_config.DB_USER,
                password = db_config.DB_PASSWORD,
                database = db_config.DB_NAME
            )
            
            # Create cursor to execute SQL commands
            self.cursor = self.connection.cursor()
            
            # Create employees table
            self.cursor.execute(db_config.CREATE_TABLE_SQL)
            self.connection.commit()
            
            print("✓ Database connected successfully!")
            return True
            
        except Exception as error:
            print(f"✗ Database connection failed: {error}")
            return False
    
# This function closes the database connection
    def disconnect(self):
        if self.cursor is not None:
            self.cursor.close()
        if self.connection is not None:
            self.connection.close()
            print("✓ Database disconnected")