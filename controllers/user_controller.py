from flask import request, jsonify
from models.user import User
from views.user_view import UserView

class UserController:
    @staticmethod
    def register_user():
        try:
            data = request.get_json()
            
            if not data or not data.get('username') or not data.get('email') or not data.get('password'):
                return UserView.validation_error('Username, email, and password are required')
            
            user = User(
                name=data['username'],
                email=data['email'],
                password=data
            )
            user.set_password(data['password'])
            
            created_user = user.save()
            
            return UserView.user_created(created_user)
            
        except Exception as e:
            if "Email already exists" in str(e):
                return UserView.conflict_error('Email already exists')
            return UserView.server_error(str(e))

    @staticmethod
    def create_user():
        try:
            data = request.get_json()
            
            if not data or not data.get('name') or not data.get('email'):
                return UserView.validation_error('Name and email are required')
            
            user = User(
                name=data['name'],
                email=data['email'],
                age=data.get('age')
            )
            
            created_user = user.save()
            
            return UserView.user_created(created_user)
            
        except Exception as e:
            if "Email already exists" in str(e):
                return UserView.conflict_error('Email already exists')
            return UserView.server_error(str(e))
    
    @staticmethod
    def get_all_users():
        try:
            users = User.get_all()
            return UserView.users_list(users)
            
        except Exception as e:
            return UserView.server_error(str(e))
    
    @staticmethod
    def get_user(user_id):
        try:
            user = User.get_by_id(user_id)
            
            if user:
                return UserView.user_detail(user)
            else:
                return UserView.not_found_error('User not found')
                
        except Exception as e:
            return UserView.server_error(str(e))
    
    @staticmethod
    def update_user(user_id):
        try:
            data = request.get_json()
            
            if not data:
                return UserView.validation_error('No data provided')
            
            updated_user = User.update(user_id, data)
            return UserView.user_updated(updated_user)
            
        except Exception as e:
            if "User not found" in str(e):
                return UserView.not_found_error('User not found')
            elif "Email already exists" in str(e):
                return UserView.conflict_error('Email already exists')
            elif "No valid fields to update" in str(e):
                return UserView.validation_error('No valid fields to update')
            return UserView.server_error(str(e))
    
    @staticmethod
    def delete_user(user_id):
        try:
            deleted_user = User.delete(user_id)
            return UserView.user_deleted(deleted_user)
            
        except Exception as e:
            if "User not found" in str(e):
                return UserView.not_found_error('User not found')
            return UserView.server_error(str(e))
    
    @staticmethod
    def health_check():
        try:
            from config.database import Database
            db_status = 'connected' if Database.get_connection() else 'disconnected'
            return UserView.health_status(db_status)
        except Exception as e:
            return UserView.health_status('disconnected', str(e))