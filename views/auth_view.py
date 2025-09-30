from flask import jsonify

class AuthView:
    
    @staticmethod
    def registration_success(user, tokens):
        return jsonify({
            'status': 'success',
            'message': 'User registered successfully'
        }), 201
    
    @staticmethod
    def login_success(user, tokens):
        return jsonify({
            'status': 'success',
            'message': 'Login successful',
            'data': {
                'user': user,
                'tokens': tokens
            }
        }), 200
    
    @staticmethod
    def token_refreshed(tokens):
        return jsonify({
            'status': 'success',
            'message': 'Token refreshed successfully',
            'data': {
                'tokens': tokens
            }
        }), 200
        
    @staticmethod
    def logout_success():
        return jsonify({
            'status': 'success',
            'message': 'Logged out successfully. Please delete the token from client side.',
            'data': {}
        }), 200
    
    # Error responses
    @staticmethod
    def validation_error(message):
        return jsonify({
            'status': 'error',
            'message': message,
            'error_type': 'validation_error'
        }), 400
    
    @staticmethod
    def unauthorized_error(message):
        return jsonify({
            'status': 'error',
            'message': message,
            'error_type': 'unauthorized'
        }), 401
    
    @staticmethod
    def conflict_error(message):
        return jsonify({
            'status': 'error',
            'message': message,
            'error_type': 'conflict'
        }), 409
    
    @staticmethod
    def server_error(message):
        return jsonify({
            'status': 'error',
            'message': 'Internal server error',
            'error_type': 'server_error',
            'details': message
        }), 500