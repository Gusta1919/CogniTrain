"""
Most imporant part.

Builds the Flask app, wires up the database and login manager, and
plugs in all the route Blueprints.
"""

import os
from flask import Flask
from dotenv import load_dotenv
from extensions import db, login_manager
from flask_cors import CORS
from models import User
from routes.profile import profile_layout

#Load environment variables from .env file
load_dotenv()

@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    """
    Tell Flask-Login which user a session belongs to.

    Flask-Login calls this on every request with the ID stored in the
    session cookie, and expects the matching User back (or None).
    """
    return db.session.get(User, int(user_id))

def create_app() -> Flask:
    """
    Create and set properties for the Flask app.

    Sets the database path and secret key, hooks up SQLAlchemy,
    Flask-Login and CORS, registers every Blueprint, and creates the
    database. 
    """
    app = Flask(__name__)
    #Where the database
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    #Secret key to keep sessions secure
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

    db.init_app(app)
    #Changing the browser rule(CORS) to allow communication between frontend and backend
    CORS(app, origins="*", supports_credentials=True)
    login_manager.init_app(app)

    from models import User, GameResult, Feedback
    from routes.results import results_bp
    from routes.users import users_bp
    from routes.feedback import feedback_bp

    # Connects all the endpoints from the other files to app.py
    app.register_blueprint(results_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(feedback_bp)
    app.register_blueprint(profile_layout)

    return app

if __name__ == '__main__':
    app = create_app()
    # Tables are created here, not inside create_app(), so tests can
    # swap in their own database before any tables get created.
    with app.app_context():
        db.create_all()
    app.run(debug=True)