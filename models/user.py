import pymysql
from config.database import Database
from werkzeug.security import generate_password_hash, check_password_hash

class User():
    
    # def set_password(self, plain_password):
    #     self.password = generate_password_hash(plain_password)

    # def check_password(self, plain_password):
        # return check_password_hash(self.password_hash, plain_password)

    def __init__(self, name=None, email=None, age=None, user_id=None, password=None):
        self.id = user_id
        self.password = password
        self.name = name
        self.email = email
        self.age = age
    
    # def save(self):
    #     connection = Database.get_connection()
    #     if not connection:
    #         raise Exception("Database connection failed")
        
    #     try:
    #         with connection.cursor() as cursor:
    #             sql = "INSERT INTO users (name, email, age, password) VALUES (%s, %s, %s, %s)"
    #             cursor.execute(sql, (self.name, self.email, self.age, self.password))
    #             connection.commit()
    #             self.id = cursor.lastrowid
    #             return self.get_by_id(self.id)
    #     except pymysql.IntegrityError as e:
    #         if "Duplicate entry" in str(e):
    #             raise Exception("Email already exists")
    #         raise Exception(f"Database error: {e}")
    #     finally:
    #         connection.close()
    
    @staticmethod
    def get_all():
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
                if 'password' in data:
                    update_fields.append("password = %s")
                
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
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'age': self.age,
            'password': self.password
        }