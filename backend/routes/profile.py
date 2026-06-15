from flask import Blueprint, request, redirect, url_for, session, render_template
from models import User, GameResult, Feedback
from extensions import db

profile_layout = Blueprint("profile", __name__)

def get_current_user():
    return User.query.first()

@profile_layout.route("/profile")
def profile():
    user = get_current_user()
    if not user:
        return "No user logged in currently"#Change to redirect(url_for("login")) after login page is made
    return f"Welcome, {user.username}!"

@profile_layout.route("/profile/change_username", methods=["POST"])
def change_username():
    user = get_current_user()
    if not user:
        return "Not logged in", 401
    
    new_username = request.form.get("username")
    if not new_username:
        return "Missing username!", 400
    user.username = new_username
    db.session.commit()

    return "Username changed!"

@profile_layout.route("/profile/change_password", methods=["POST"])
def change_password():
    user = get_current_user()
    if not user:
        return "Not logged in", 401
     
    new_password = request.form.get("password")
    if not new_password:
        return "Missing password!", 400
    user.password = new_password
    db.session.commit()

    return "Password changed!"

