from flask import Blueprint, request, redirect, url_for, session, render_template
from models import User, GameResult, Feedback
from extensions import db

profile_layout = Blueprint("profile", __name__)

def get_current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return User.query.get(user_id)

@profile_layout.route("/profile")
def profile():
    user = get_current_user()
    if not user:
        return "No user logged in currently"#Change to redirect(url_for("login")) after login page is made
    return f"Welcome, {user.username}!"