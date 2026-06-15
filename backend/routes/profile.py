from flask import Blueprint, request, redirect, url_for, session, render_template, Response
from models import User, GameResult, Feedback
from extensions import db

profile_layout = Blueprint("profile", __name__)

def get_current_user() -> User | None:
    """
    Check what user is currently logged in.
    Returns None if no user is logged in.
    """
    user_id = session.get("user_id")
    if not user_id:
        return None
    return User.query.get(user_id)

@profile_layout.route("/profile")
def profile() -> Response | str:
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
    
    new_username = request.form.get("username")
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
     
    new_password = request.form.get("password")
    if not new_password:
        return "Missing password!", 400
    user.password = new_password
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
    
    password = request.form.get("password")
    
    if not password:
        return "Password required!", 400
    
    if password != user.password:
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
    
    password = request.form.get("password")
    
    if not password:
        return "Password required!", 400
    
    if password != user.password:
        return "Incorrect password!", 403
    
    Feedback.query.filter_by(user_id=user.id).delete()
    GameResult.query.filter_by(user_id=user.id).delete()
    db.session.delete(user)
    db.session.commit()
    return "Deleted profile!", 200

