from flask import Blueprint, request, jsonify, Response
from typing import Tuple, Any
from werkzeug.security import generate_password_hash, check_password_hash  
from extensions import db
from models import User
from auth import is_password_valid
from flask_login import login_user
users_bp = Blueprint('users', __name__)

@users_bp.route('/users', methods=['POST'])
def register_user() -> Tuple[Response, int]:
    """Endpoint to register a new user. (registration, password hashing, save to database)"""
    
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"error": "Username and password are required."}), 400
    
    if not is_password_valid(data['password']):
        return jsonify({"error": "Password is too weak."}), 400
    
    existing_user = User.query.filter_by(username=data['username']).first()
    if existing_user:
        return jsonify({"error": "Username already exists."}), 409
    
    hashed_password = generate_password_hash(data['password'])
    
    new_user = User(username=data['username'], password=hashed_password, name=data.get('name'), age=data.get('age'), gender=data.get('gender'), profession=data.get('profession'), computer_experience=data.get('computer_experience'))
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({"id": new_user.id}), 201

@users_bp.route('/login', methods=['POST'])
def login() -> Tuple[Response, int]:
    """POST endpoint to log in a user. (check username and password, create session)"""
    
    data = request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"error": "Username and password are required."}), 400
    
    user = User.query.filter_by(username=data['username']).first()
    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({"error": "Invalid username or password."}), 401

    login_user(user)
    return jsonify({"user_id": user.id, "username": user.username}), 200

    