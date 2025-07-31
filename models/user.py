import pymysql
from config.database import Database

class User:
    """User model for database operations"""
    
    def __init__(self, name=None, email=None, age=None, user_id=None):
        self.id = user_id
        self.name = name
        self.email = email
        self.age = age
    
    def save(self):
        """Save user to database (CREATE)"""
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                sql = "INSERT INTO users (name, email, age) VALUES (%s, %s, %s)"
                cursor.execute(sql, (self.name, self.email, self.age))
                connection.commit()
                self.id = cursor.lastrowid
                return self.get_by_id(self.id)
        except pymysql.IntegrityError as e:
            if "Duplicate entry" in str(e):
                raise Exception("Email already exists")
            raise Exception(f"Database error: {e}")
        finally:
            connection.close()
    
    @staticmethod
    def get_all():
        """Get all users from database (READ)"""
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM users ORDER BY created_at DESC")
                return cursor.fetchall()
        finally:
            connection.close()
    
    @staticmethod
    def get_by_id(user_id):
        """Get user by ID (READ)"""
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
                return cursor.fetchone()
        finally:
            connection.close()
    
    @staticmethod
    def update(user_id, data):
        """Update user by ID (UPDATE)"""
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                # Check if user exists
                cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
                if not cursor.fetchone():
                    raise Exception("User not found")
                
                # Build update query dynamically
                update_fields = []
                values = []
                
                if 'name' in data:
                    update_fields.append("name = %s")
                    values.append(data['name'])
                if 'email' in data:
                    update_fields.append("email = %s")
                    values.append(data['email'])
                if 'age' in data:
                    update_fields.append("age = %s")
                    values.append(data['age'])
                
                if not update_fields:
                    raise Exception("No valid fields to update")
                
                values.append(user_id)
                sql = f"UPDATE users SET {', '.join(update_fields)} WHERE id = %s"
                cursor.execute(sql, values)
                connection.commit()
                
                return User.get_by_id(user_id)
                
        except pymysql.IntegrityError as e:
            if "Duplicate entry" in str(e):
                raise Exception("Email already exists")
            raise Exception(f"Database error: {e}")
        finally:
            connection.close()
    
    @staticmethod
    def delete(user_id):
        """Delete user by ID (DELETE)"""
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
                user = cursor.fetchone()
                
                if not user:
                    raise Exception("User not found")
                
                cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
                connection.commit()
                
                return user
        finally:
            connection.close()
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'age': self.age
        }