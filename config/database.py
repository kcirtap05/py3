import os
import pymysql
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Database:
    """Database connection manager"""
    
    @staticmethod
    def get_connection():
        """Create and return a database connection"""
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST'),
                user=os.getenv('DB_USER'),
                password=os.getenv('DB_PASSWORD'),
                database=os.getenv('DB_NAME'),
                port=int(os.getenv('DB_PORT', 3306)),
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor
            )
            return connection
        except Exception as e:
            print(f"Database connection error: {e}")
            return None
    
    @staticmethod
    def init_database():
        """Initialize database tables"""
        connection = Database.get_connection()
        if connection:
            try:
                with connection.cursor() as cursor:
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS users (
                            id INT AUTO_INCREMENT PRIMARY KEY,
                            name VARCHAR(100) NOT NULL,
                            email VARCHAR(100) UNIQUE NOT NULL,
                            age INT,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    ''')
                    connection.commit()
                    print("✅ Database initialized successfully!")
            except Exception as e:
                print(f"Error initializing database: {e}")
            finally:
                connection.close()