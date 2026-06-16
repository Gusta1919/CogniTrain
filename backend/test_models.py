import pytest
from flask import Flask
from models import User
from extensions import db

@pytest.mark.parametrize("username, password", [("JakubTest", "fake_password")])
def test_new_user(app: Flask, username: str, password: str) -> None:
    """
    Test that a new User object can be correctly added and saved to the database.
    """
    with app.app_context():
        new_user = User(username=username, password=password)
        db.session.add(new_user)
        db.session.commit()

        # ASSERTIONS
        assert User.query.count() == 1
        saved_user = User.query.first()
        assert saved_user.username == "JakubTest"