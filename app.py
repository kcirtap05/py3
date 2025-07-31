from flask import Flask
from flask_cors import CORS
from config.database import Database
from controllers.user_controller import UserController


app = Flask(__name__)
CORS(app)  


app.config['JSON_SORT_KEYS'] = False


@app.route('/users', methods=['POST'])
def create_user():
    return UserController.create_user()

@app.route('/users', methods=['GET'])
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
    print("🚀 Starting CRUD API with MVC structure...")
    print("📁 Project structure:")
    print("   ├── app.py (Main application)")
    print("   ├── config/database.py (Database configuration)")
    print("   ├── models/user.py (User model)")
    print("   ├── controllers/user_controller.py (Business logic)")
    print("   └── views/user_view.py (Response formatting)")
    print()
    
    Database.init_database()
    
    app.run(debug=True, host='0.0.0.0', port=5050)