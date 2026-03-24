from flask import Blueprint, jsonify, request
from validators import validate_user_data

user_bp = Blueprint('user_api', __name__)

users = [
    {"id": 1, "name": "Nguyen Van A", "email": "a@gmail.com"}
]

@user_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify({"message": "Lấy danh sách user thành công!", "data": users}), 200

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json(silent=True)
    
    error_message = validate_user_data(data, is_update=False)
    if error_message:
        return jsonify({"message": error_message}), 400

    new_id = users[-1]['id'] + 1 if len(users) > 0 else 1
    new_user = {
        "id": new_id,
        "name": str(data['name']).strip(),
        "email": str(data['email']).strip()
    }
    users.append(new_user)
    
    return jsonify({"message": "Thêm user thành công!", "data": new_user}), 201

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user_to_update = next((user for user in users if user['id'] == user_id), None)
            
    if not user_to_update:
        return jsonify({"message": "Không tìm thấy user!"}), 404

    data = request.get_json(silent=True)
    
    error_message = validate_user_data(data, is_update=True)
    if error_message:
         return jsonify({"message": error_message}), 400

    if 'name' in data:
        user_to_update['name'] = str(data['name']).strip()
    if 'email' in data:
        user_to_update['email'] = str(data['email']).strip()

    return jsonify({"message": "Cập nhật user thành công!", "data": user_to_update}), 200

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users 
    
    user_exists = any(user['id'] == user_id for user in users)
    if not user_exists:
        return jsonify({"message": "Không tìm thấy user để xóa!"}), 404

    users = [user for user in users if user['id'] != user_id]
    
    return jsonify({"message": f"Đã xóa user ID {user_id} thành công!"}), 200