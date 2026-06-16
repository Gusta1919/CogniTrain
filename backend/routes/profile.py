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
def profile() -> tuple [str, int]:
    """
    Displays profile page of the user.
    """
    user = get_current_user()
    if not user:
        return "Not logged in!", 401 #Change to redirect(url_for("login")) after login page is made
    return f"Welcome, {user.username}!", 200

@profile_layout.route("/profile/change_username", methods=["POST"])
def change_username() -> tuple[str, int]:
    """
    Allows users to change their username.
    Returns an error if user is not logged in.
    Returns an error if username is missing or already in use.
    """
    user = get_current_user()
    if not user:
        return "Not logged in!", 401 #Change to redirect(url_for("login")) after login page is made
    
    data = request.get_json(silent=True) or {}
    new_username = data.get("username")
    if not new_username:
        return "Missing username!", 400
    if new_username != user.username:
        if User.query.filter_by(username=new_username).first():
            return "Username already in use!", 409
    user.username = new_username
    db.session.commit()

    return "Username changed!", 200

@profile_layout.route("/profile/change_password", methods=["POST"])
def change_password() -> tuple[str, int]:
    """
    Allows users to change their password.
    Returns an error if user is not logged in.
    Returns an error if password is missing.
    """
    user = get_current_user()
    if not user:
        return "Not logged in!", 401 #Change to redirect(url_for("login")) after login page is made
     
    data = request.get_json(silent=True) or {}
    new_password = data.get("password")
    if not new_password:
        return "Missing password!", 400
    user.password = generate_password_hash(new_password)
    db.session.commit()

    return "Password changed!", 200

@profile_layout.route("/profile/reset_data", methods=["POST"])
def reset_data() -> tuple[str, int]:
    """
    Allows users to reset the data associated with their account.
    Returns an error if user is not logged in.
    Requires password authentication.
    """
    user = get_current_user()
    if not user:
        return "Not logged in!", 401 #Change to redirect(url_for("login")) after login page is made
    
    data = request.get_json(silent=True) or {}
    password = data.get("password")
    
    if not password:
        return "Password required!", 400
    
    if not check_password_hash(user.password, password):
        return "Incorrect password!", 403
    
    GameResult.query.filter_by(user_id=user.id).delete()
    Feedback.query.filter_by(user_id=user.id).delete()
    db.session.commit()
    return "Reset user data!", 200

@profile_layout.route("/profile/delete_profile", methods=["POST"])
def delete_profile() -> tuple[str, int]:
    """
    Allows user to delete their account along with all associated data.
    Returns an error if user is not logged in.
    Requires password authentication.
    """
    user = get_current_user()
    if not user:
        return "Not logged in!", 401 #Change to redirect(url_for("login")) after login page is made
    
    data = request.get_json(silent=True) or {}
    password = data.get("password")
    
    if not password:
        return "Password required!", 400
    
    if not check_password_hash(user.password, password):
        return "Incorrect password!", 403
    
    Feedback.query.filter_by(user_id=user.id).delete()
    GameResult.query.filter_by(user_id=user.id).delete()
    logout_user()
    db.session.delete(user)
    db.session.commit()
    return "Deleted profile!", 200

@profile_layout.route("/logout", methods=["POST"])
def logout() -> tuple[Response, int]:
    """
    Allows user to log out.
    """
    logout_user()
    return jsonify({
        "message" : "Logged out"
    }), 200

