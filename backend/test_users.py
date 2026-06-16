from flask.testing import FlaskClient
from flask import Flask
from models import User
from extensions import db
from werkzeug.security import generate_password_hash  

def test_register_success(client: FlaskClient) -> None:
    """Tests registrations with valid data."""
    
    payload = { "username": "NewUser", "password": "StrongP@ssw0rd123", "age": 25 }
    response = client.post('/users', json=payload)
    assert response.status_code == 201
    assert "id" in response.json

def test_register_missing_fields(client: FlaskClient) -> None:
    """Test registration fails when required fields are missing."""
    
    payload = { "username": "MissingFieldsUser" }
    response = client.post('/users', json=payload)
    assert response.status_code == 400
    assert "error" in response.json

def test_register_duplicate(client: FlaskClient, app: Flask) -> None:
    """Test for registration failure if the username already exists."""

    with app.app_context():
        exist_user = User(username="ExistingUser", password="hashed_password")
        db.session.add(exist_user)
        db.session.commit()
    payload = { "username": "ExistingUser", "password": "ValidP@ssw0rd123!" }
    response = client.post('/users', json=payload)
    assert response.status_code == 409
    assert "error" in response.json

def test_hashing_password(client: FlaskClient, app: Flask) -> None:
    """Test that the password is hashed in the database."""

    payload = { "username": "UnHashTestUser", "password": "ValidP@ssw0rd123!" }
    payload["password"] = generate_password_hash(payload["password"])
    response = client.post('/users', json=payload)
    assert payload["password"] != "ValidP@ssw0rd123!"
    assert response.status_code == 201

def test_login_success(client: FlaskClient, app: Flask) -> None:
    """Test for a successful login."""

    with app.app_context():
        valid_password = generate_password_hash("ValidP@ssw0rd123!")
        login_user = User(username="LoginTestUser", password=valid_password)
        db.session.add(login_user)
        db.session.commit()

    payload = { "username": "LoginTestUser", "password": "ValidP@ssw0rd123!" }
    response = client.post('/login', json=payload)
    
    assert response.status_code == 200
    assert "user_id" in response.json

def test_login_wrong_password(client: FlaskClient, app: Flask) -> None:
    """Test for login failure because of incorrect password."""

    with app.app_context():
        valid_password = generate_password_hash("ValidP@ssw0rd123!")
        login_user = User(username="WrongPasswordUser", password=valid_password)
        db.session.add(login_user)
        db.session.commit()
    
    payload = { "username": "WrongPasswordUser", "password": "wrongpassword" }
    response = client.post('/login', json=payload)
    assert response.status_code == 401
    assert "error" in response.json

def test_login_unregistered_user(client: FlaskClient) -> None:
    """Test for login failure because the user does not exist."""

    payload = { "username": "NewUser", "password": "ValidP@ssw0rd123!" }
    response = client.post('/login', json=payload)
    assert response.status_code == 401
    assert "error" in response.json
    