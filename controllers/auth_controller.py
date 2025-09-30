from flask import request, jsonify, g
from models.auth import Auth
from views.auth_view import AuthView

class AuthController:
    
    @staticmethod
    def register(data):
        try:
            # Register user
            user = Auth.register_user(
                name=data['name'],
                email=data['email'],
                password=data['password'],
                age=data.get('age')
            )
            
            # Generate tokens
            tokens = Auth.generate_tokens(user['id'], user['email'])
            
            return AuthView.registration_success(user, tokens)
            
        except Exception as e:
            if "already exists" in str(e):
                return AuthView.conflict_error('Email already exists')
            return AuthView.server_error(str(e))
    
    @staticmethod
    def login():
        try:
            data = request.get_json()
            
            # Validate required fields
            if not data or not data.get('email') or not data.get('password'):
                return AuthView.validation_error('Email and password are required')
            
            # Authenticate user
            user = Auth.authenticate_user(data['email'], data['password'])
            
            # Generate tokens
            tokens = Auth.generate_tokens(user['id'], user['email'])
            
            return AuthView.login_success(user, tokens)
            
        except Exception as e:
            if "Invalid email or password" in str(e):
                return AuthView.unauthorized_error('Invalid email or password')
            return AuthView.server_error(str(e))
    
    @staticmethod
    def refresh_token():
        try:
            data = request.get_json()
            
            if not data or not data.get('refresh_token'):
                return AuthView.validation_error('Refresh token is required')
            
            # Refresh access token
            new_tokens = Auth.refresh_access_token(data['refresh_token'])
            
            return AuthView.token_refreshed(new_tokens)
            
        except Exception as e:
            return AuthView.unauthorized_error(str(e))

    
    @staticmethod
    def logout():
        # In a stateless JWT setup, logout is handled client-side by deleting the token
        try:
            return AuthView.logout_success()
        except Exception as e:
            return AuthView.server_error(str(e))