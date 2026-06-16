from flask import Blueprint, jsonify
from models import GameResult, Feedback
from database_llm import feedback_groq

feedback_bp = Blueprint('feedback', __name__)

@feedback_bp.route('/feedback/<int:user_id>', methods=['GET'])
def get_feedback(user_id:int)->tuple:

    """
        Returns the latest feedback from the database and also calls on groq to create new feedback
        Args: user_id: the id of the user for which the feedback is being generated.
        Returns: feedback text in json format with 200 status or 404 in the case that there is no information to go on
    """
    
    latest_result = GameResult.query.filter_by(user_id=user_id).order_by(GameResult.timestamp.desc()).first()
    if not latest_result:
        return jsonify({'error': 'No game results found for this user.'}), 404

    feedback_text = feedback_groq(user_id, latest_result.id)
    return jsonify({'feedback_text': feedback_text}), 200

@feedback_bp.route('/feedback/history/<int:user_id>', methods=['GET'])
def get_feedback_history(user_id:int)->tuple:

    """
        Returns the history of the user from the database in the order of latest to earliest
        Args: user_id: the id of the user for which the history of the feedback is being generated
        Returns: json array containg all the feedback from the past games from the database alongside the id and the date that they were created at
    """
    
    history = Feedback.query.filter_by(user_id=user_id).order_by(Feedback.created_at.desc()).all()
    return jsonify([{
        'id': f.id,
        'feedback_text': f.feedback_text,
        'created_at': f.created_at
    } for f in history])
