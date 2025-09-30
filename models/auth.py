import bcrypt
import jwt
import pymysql
from datetime import datetime, timedelta
from config.database import Database
from config.jwt_config import JWTConfig

class Auth:
    
    @staticmethod
    def hash_password(password):
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password, hashed_password):
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
    
    @staticmethod
    def register_user(name, email, password, age=None):
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                # Check if user already exists
                cursor.execute("SELECT id FROM users WHERE email = %s", (email))
                if cursor.fetchone():
                    raise Exception("User already exists")
                
                # Hash password
                hashed_password = Auth.hash_password(password)
                
                # Insert new user
                sql = "INSERT INTO users (name, email, password, age) VALUES (%s, %s, %s, %s)"
                cursor.execute(sql, (name, email, hashed_password, age))
                connection.commit()
                
                user_id = cursor.lastrowid
                
                # Get created user (without password)
                cursor.execute("SELECT id, name, email, age, created_at FROM users WHERE id = %s", (user_id,))
                user = cursor.fetchone()
                
                return user
                
        except pymysql.IntegrityError as e:
            if "Duplicate entry" in str(e):
                raise Exception("Email already exists")
            raise Exception(f"Database error: {e}")
        finally:
            connection.close()
    
    @staticmethod
    def authenticate_user(email, password):
        connection = Database.get_connection()
        if not connection:
            raise Exception("Database connection failed")
        
        try:
            with connection.cursor() as cursor:
                # Get user with password
                cursor.execute("SELECT id, name, email, password, age, created_at FROM users WHERE email = %s", (email,))
                user = cursor.fetchone()
                
                if not user:
                    raise Exception("Invalid email or password")
                
                # Verify password
                if not Auth.verify_password(password, user['password']):
                    raise Exception("Invalid email or password")
                
                # Remove password from user data
                user_data = {k: v for k, v in user.items() if k != 'password'}
                
                return user_data
                
        finally:
            connection.close()
    
    @staticmethod
    def generate_tokens(user_id, email):
        now = datetime.utcnow()
        
        # Access token payload
        access_payload = {
            'user_id': user_id,
            'email': email,
            'type': 'access',
            'iat': now,
            'exp': now + JWTConfig.JWT_ACCESS_TOKEN_EXPIRES
        }
        
        # Refresh token payload
        refresh_payload = {
            'user_id': user_id,
            'email': email,
            'type': 'refresh',
            'iat': now,
            'exp': now + JWTConfig.JWT_REFRESH_TOKEN_EXPIRES
        }
        
        # Generate tokens
        access_token = jwt.encode(access_payload, JWTConfig.JWT_SECRET_KEY, algorithm=JWTConfig.JWT_ALGORITHM)
        refresh_token = jwt.encode(refresh_payload, JWTConfig.JWT_SECRET_KEY, algorithm=JWTConfig.JWT_ALGORITHM)
        
        return {
            'access_token': access_token,
            'refresh_token': refresh_token,
            'expires_in': int(JWTConfig.JWT_ACCESS_TOKEN_EXPIRES.total_seconds())
        }
    
    @staticmethod
    def verify_token(token, token_type='access'):
        try:
            payload = jwt.decode(token, JWTConfig.JWT_SECRET_KEY, algorithms=[JWTConfig.JWT_ALGORITHM])
            
            # Check token type
            if payload.get('type') != token_type:
                raise Exception("Invalid token type")
            
            # Check if token is expired
            if datetime.utcnow() > datetime.fromtimestamp(payload['exp']):
                raise Exception("Token has expired")
            
            return payload
            
        except jwt.ExpiredSignatureError:
            raise Exception("Token has expired")
        except jwt.InvalidTokenError:
            raise Exception("Invalid token")
    
    @staticmethod
    def refresh_access_token(refresh_token):
        try:
            # Verify refresh token
            payload = Auth.verify_token(refresh_token, token_type='refresh')
            
            # Generate new access token
            tokens = Auth.generate_tokens(payload['user_id'], payload['email'])
            
            return {
                'access_token': tokens['access_token'],
                'expires_in': tokens['expires_in']
            }
            
        except Exception as e:
            raise Exception(f"Failed to refresh token: {str(e)}")
    
    @staticmethod
    def get_user_from_token(token):
        try:
            payload = Auth.verify_token(token)
            user_id = payload['user_id']
            
            connection = Database.get_connection()
            if not connection:
                raise Exception("Database connection failed")
            
            try:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, name, email, age, created_at FROM users WHERE id = %s", (user_id,))
                    user = cursor.fetchone()
                    
                    if not user:
                        raise Exception("User not found")
                    
                    return user
            finally:
                connection.close()
                
        except Exception as e:
            raise Exception(f"Failed to get user from token: {str(e)}")