from flask import Flask, request, jsonify
from flask_cors import CORS
from config.database import Database
from controllers.user_controller import UserController
from controllers.auth_controller import AuthController
from middleware.jwt_middleware import token_required
from pydantic import ValidationError
from requests.register_user_request import RegisterUserRequest
from views.auth_view import AuthView


app = Flask(__name__)
CORS(app)  


app.config['SECRET_KEY'] = 'de3a21c32dd61b24e6d3784f9b4626aa' 
app.config['JSON_SORT_KEYS'] = False



@app.route('/auth/register', methods=['POST'])
def register():
    try:
        data = RegisterUserRequest(**request.json).model_dump()
        return AuthController.register(data)
    except ValidationError as error:
        return AuthView.validation_error(error.errors())

@app.route('/auth/login', methods=['POST'])
def login():
    return AuthController.login()

@app.route('/users', methods=['POST'])
@token_required
def create_user():
    return UserController.create_user()
    
@app.route('/users', methods=['GET'])
@token_required
def get_all_users():
    return UserController.get_all_users()
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return UserController.get_user(user_id)

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    return UserController.update_user(user_id)

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    return UserController.delete_user(user_id)


@app.route('/health', methods=['GET'])
def health_check():
    return UserController.health_check()

@app.errorhandler(404)
def not_found(error):
    from views.user_view import UserView
    return UserView.not_found_error('Endpoint not found')

@app.errorhandler(405)
def method_not_allowed(error):
    from views.user_view import UserView
    return UserView.validation_error('Method not allowed')

@app.errorhandler(500)
def internal_error(error):
    from views.user_view import UserView
    return UserView.server_error('Internal server error')



if __name__ == '__main__':
    
    Database.init_database()
    
    app.run(debug=True, host='0.0.0.0', port=5050)