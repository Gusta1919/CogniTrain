"""
Creates database tables: User, GameResult, and Feedback.
"""

from datetime import datetime, timezone
from extensions import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    """Stores user information + optional survey data from registration."""

    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(70), unique=True, nullable=False)
    password = db.Column(db.String(250), nullable=False)
    name = db.Column(db.String(40))
    age = db.Column(db.Integer)
    gender = db.Column(db.String(20))
    profession = db.Column(db.String(100))
    computer_experience = db.Column(db.String(1000))
    creation_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self) -> str:
        return f'<User {self.username}>'

class GameResult(db.Model):
    """Stores score and timestamp for a single game played by a user."""

    __tablename__ = 'game_results'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    game_type = db.Column(db.String(50), nullable=False)
    score = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self) -> str:
        return f'<GameResult {self.game_type} {self.score}>'

class Feedback(db.Model):
    """Stores one AI-generated feedback message connected to a user and a game result."""

    __tablename__ = 'feedback'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    game_result_id = db.Column(db.Integer, db.ForeignKey('game_results.id'), nullable=False)
    feedback_text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self) -> str:
        return f'<Feedback {self.id} for User {self.user_id}>'
