from functools import wraps
from flask import request, jsonify, g
from models.auth import Auth

def token_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = None
        
        auth_header = request.headers.get('Authorization')
        
        if auth_header:
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({
                    'status': 'error',
                    'message': 'Invalid token format. Use: Bearer <token>',
                    'error_type': 'authentication_error'
                }), 401
        
        if not token:
            return jsonify({
                'status': 'error',
                'message': 'Token is missing. Please provide a valid token.',
                'error_type': 'authentication_error'
            }), 401
        
        try:
            current_user = Auth.get_user_from_token(token)
            g.current_user = current_user  
            
        except Exception as e:
            return jsonify({
                'status': 'error',
                'message': str(e),
                'error_type': 'authentication_error'
            }), 401
        
        return f(*args, **kwargs)
    
    return decorated_function
