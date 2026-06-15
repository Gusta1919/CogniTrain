import pytest
from flask import Flask
from flask.testing import FlaskClient
from typing import Generator
from app import create_app
from extensions import db

@pytest.fixture
def app() -> Generator[Flask, None, None]:
    '''Fixture for creating a Flask application instance for testing.'''
    test_app = create_app()
    test_app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })
    with test_app.app_context():
        db.create_all()
        yield test_app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app: Flask) -> FlaskClient:
    '''Fixture for creating a test client for the Flask application.'''
    return app.test_client()