from flask import jsonify

class UserView:
    """View layer for formatting API responses"""
    
    @staticmethod
    def user_created(user):
        """Response for successfully created user"""
        return jsonify({
            'status': 'success',
            'message': 'User created successfully',
            'data': {
                'user': user
            }
        }), 201
    
    @staticmethod
    def users_list(users):
        """Response for list of users"""
        return jsonify({
            'status': 'success',
            'message': f'Retrieved {len(users)} users',
            'data': {
                'users': users,
                'count': len(users)
            }
        }), 200
    
    @staticmethod
    def user_detail(user):
        """Response for single user detail"""
        return jsonify({
            'status': 'success',
            'message': 'User retrieved successfully',
            'data': {
                'user': user
            }
        }), 200
    
    @staticmethod
    def user_updated(user):
        """Response for successfully updated user"""
        return jsonify({
            'status': 'success',
            'message': 'User updated successfully',
            'data': {
                'user': user
            }
        }), 200
    
    @staticmethod
    def user_deleted(user):
        """Response for successfully deleted user"""
        return jsonify({
            'status': 'success',
            'message': 'User deleted successfully',
            'data': {
                'deleted_user': user
            }
        }), 200
    
    @staticmethod
    def health_status(db_status, error=None):
        """Response for health check"""
        response_data = {
            'status': 'success',
            'message': 'API is running',
            'data': {
                'api_status': 'running',
                'database_status': db_status
            }
        }
        
        if error:
            response_data['data']['error'] = error
            
        return jsonify(response_data), 200
    
    @staticmethod
    def validation_error(message):
        """Response for validation errors"""
        return jsonify({
            'status': 'error',
            'message': message,
            'error_type': 'validation_error'
        }), 400
    
    @staticmethod
    def not_found_error(message):
        """Response for not found errors"""
        return jsonify({
            'status': 'error',
            'message': message,
            'error_type': 'not_found'
        }), 404
    
    @staticmethod
    def conflict_error(message):
        """Response for conflict errors (e.g., duplicate email)"""
        return jsonify({
            'status': 'error',
            'message': message,
            'error_type': 'conflict'
        }), 409
    
    @staticmethod
    def server_error(message):
        """Response for server errors"""
        return jsonify({
            'status': 'error',
            'message': 'Internal server error',
            'error_type': 'server_error',
            'details': message
        }), 500