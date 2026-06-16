
"""
Stores shared Flask extensions: database and login manager. 
This allows us to avoid circular imports between app.py and models.py.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()