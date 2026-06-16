from flask import Blueprint, request, jsonify, Response
from models import User, GameResult, Feedback
from extensions import db
from werkzeug.security import check_password_hash, generate_password_hash
from flask_login import current_user, logout_user


profile_layout = Blueprint("profile", __name__)

def get_current_user() -> User | None:
    """
    Check what user is currently logged in.
    Returns None if no user is logged in.
    """
    return current_user if current_user.is_authenticated else None

@profile_layout.route("/profile")
def profile() -> tuple[Response, int]:
    """
    Returns the logged-in user's profile info as JSON.
    """
    user = get_current_user()
    if not user:
        return jsonify({"error": "Not logged in!"}), 401

    return jsonify({
        "id": user.id,
        "username": user.username,
        "name": user.name,
        "age": user.age,
        "gender": user.gender,
        "profession": user.profession,
        "computer_experience": user.computer_experience
    }), 200

@profile_layout.route("/profile", methods=["PUT"])
def update_profile() -> tuple[Response, int]:
    """
    Allows users to update their survey info (name, age, gender, profession, computer experience).
    Returns an error if user is not logged in.
    """
    user = get_current_user()
    if not user:
        return jsonify({"error": "Not logged in!"}), 401

    data = request.get_json(silent=True) or {}
    user.name = data.get("name", user.name)
    user.age = data.get("age", user.age)
    user.gender = data.get("gender", user.gender)
    user.profession = data.get("profession", user.profession)
    user.computer_experience = data.get("computer_experience", user.computer_experience)
    db.session.commit()

    return jsonify({
        "id": user.id,
        "username": user.username,
        "name": user.name,
        "age": user.age,
        "gender": user.gender,
        "profession": user.profession,
        "computer_experience": user.computer_experience
    }), 200

@profile_layout.route("/profile/change_username", methods=["POST"])
def change_username() -> tuple[Response, int]:
    """
    Allows users to change their username.
    Returns an error if user is not logged in.
    Returns an error if username is missing or already in use.
    """
    user = get_current_user()
    if not user:
        return jsonify({"error": "Not logged in!"}), 401

    data = request.get_json(silent=True) or {}
    new_username = data.get("username")
    if not new_username:
        return jsonify({"error": "Missing username!"}), 400
    if new_username != user.username:
        if User.query.filter_by(username=new_username).first():
            return jsonify({"error": "Username already in use!"}), 409
    user.username = new_username
    db.session.commit()

    return jsonify({"message": "Username changed!", "username": user.username}), 200

@profile_layout.route("/profile/change_password", methods=["POST"])
def change_password() -> tuple[Response, int]:
    """
    Allows users to change their password.
    Returns an error if user is not logged in.
    Returns an error if password is missing.
    """
    user = get_current_user()
    if not user:
        return jsonify({"error": "Not logged in!"}), 401

    data = request.get_json(silent=True) or {}
    new_password = data.get("password")
    if not new_password:
        return jsonify({"error": "Missing password!"}), 400
    user.password = generate_password_hash(new_password)
    db.session.commit()

    return jsonify({"message": "Password changed!"}), 200

@profile_layout.route("/profile/reset_data", methods=["POST"])
def reset_data() -> tuple[Response, int]:
    """
    Allows users to reset the data associated with their account.
    Returns an error if user is not logged in.
    Requires password authentication.
    """
    user = get_current_user()
    if not user:
        return jsonify({"error": "Not logged in!"}), 401

    data = request.get_json(silent=True) or {}
    password = data.get("password")

    if not password:
        return jsonify({"error": "Password required!"}), 400

    if not check_password_hash(user.password, password):
        return jsonify({"error": "Incorrect password!"}), 403

    GameResult.query.filter_by(user_id=user.id).delete()
    Feedback.query.filter_by(user_id=user.id).delete()
    db.session.commit()
    return jsonify({"message": "Reset user data!"}), 200

@profile_layout.route("/profile/delete_profile", methods=["POST"])
def delete_profile() -> tuple[Response, int]:
    """
    Allows user to delete their account along with all associated data.
    Returns an error if user is not logged in.
    Requires password authentication.
    """
    user = get_current_user()
    if not user:
        return jsonify({"error": "Not logged in!"}), 401

    data = request.get_json(silent=True) or {}
    password = data.get("password")

    if not password:
        return jsonify({"error": "Password required!"}), 400

    if not check_password_hash(user.password, password):
        return jsonify({"error": "Incorrect password!"}), 403

    Feedback.query.filter_by(user_id=user.id).delete()
    GameResult.query.filter_by(user_id=user.id).delete()
    db.session.delete(user)
    db.session.commit()
    logout_user()
    return jsonify({"message": "Deleted profile!"}), 200

@profile_layout.route("/logout", methods=["POST"])
def logout() -> tuple[Response, int]:
    """
    Allows user to log out.
    """
    logout_user()
    return jsonify({
        "message" : "Logged out"
    }), 200

