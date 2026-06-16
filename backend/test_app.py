from flask import Flask
from app import load_user
from models import User
from extensions import db


def test_load_user(app: Flask) -> None:
    """Test that load_user returns the correct User, or None if not found."""
    with app.app_context():
        user = User(username="LoadUserTester", password="fake_password")
        db.session.add(user)
        db.session.commit()

        assert load_user(str(user.id)) == user
        assert load_user("99999") is None