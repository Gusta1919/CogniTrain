from flask.testing import FlaskClient
from flask import Flask
from models import User, GameResult, Feedback
from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

def test_delete_user(app: Flask) -> None:
    """
    Tests the delete_user function
    """
    user = User(
        username="DeleteUser",
        password="IHopeThisWorks"
    )

    db.session.add(user)
    db.session.commit()
    db.session.delete(user)
    db.session.commit()
    deleted_user = User.query.filter_by(username="DeleteUser").first()
    assert deleted_user is None

def test_logout_user(client: FlaskClient) -> None:
    """
    Test if the logout_user function works
    """
    response = client.post("/logout")
    assert response.status_code == 200

def test_password_hashing(app:Flask) -> None:
    """
    Tests if passwords are stored hashed.
    """
    with app.app_context():
        password = "ThisOneWorks789!"

    user = User(
        username ="ITestHashing",
        password = generate_password_hash(password)
    )
    db.session.add(user)
    db.session.commit()
    user_1 = User.query.filter_by(username="ITestHashing").first()
    assert user_1 is not None
    assert user_1.password != password
    assert check_password_hash(user_1.password, password)

def test_if_username_misses(client:FlaskClient) -> None:
    """
    Check if change_username fails when no username is provided.
    """
    response = client.post("/profile/change_username", json={})
    assert response.status_code == 400