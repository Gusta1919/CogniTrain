import pytest
from flask import Flask
from models import User, GameResult, Feedback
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

def test_new_game_result(app: Flask) -> None:
    """
    Test that a new GameResult can be stored and linked to a user.
    """
    with app.app_context():
        user = User(username="GameResultTester", password="fake_password")
        db.session.add(user)
        db.session.commit()

        result = GameResult(user_id=user.id, game_type="reaction_time", score=284.5)
        db.session.add(result)
        db.session.commit()

        # ASSERTIONS
        assert GameResult.query.count() == 1
        saved_result = GameResult.query.first()
        assert saved_result.user_id == user.id
        assert saved_result.game_type == "reaction_time"
        assert saved_result.score == 284.5

def test_new_feedback(app: Flask) -> None:
    """
    Test that a new Feedback entry can be saved and linked to a user and game result.
    """
    with app.app_context():
        user = User(username="FeedbackTester", password="fake_password")
        db.session.add(user)
        db.session.commit()

        result = GameResult(user_id=user.id, game_type="typing_speed", score=60)
        db.session.add(result)
        db.session.commit()

        feedback = Feedback(user_id=user.id, game_result_id=result.id, feedback_text="Works:)")
        db.session.add(feedback)
        db.session.commit()

        # ASSERTIONS
        assert Feedback.query.count() == 1
        saved_feedback = Feedback.query.first()
        assert saved_feedback.user_id == user.id
        assert saved_feedback.game_result_id == result.id
        assert saved_feedback.feedback_text == "Works:)"