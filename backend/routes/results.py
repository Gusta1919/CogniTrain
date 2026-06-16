"""
Communication with endpoints in purpose to gather and save game 
results/data to the database.
"""

from typing import Tuple
from flask import Blueprint, request, jsonify, Response
from models import GameResult
from extensions import db

#Blueprint connecting the endpoints in this file to app.py
results_bp = Blueprint('results', __name__)

@results_bp.route('/results', methods=['POST'])
def save_result() -> Tuple[Response, int]:
    """
    Saving the new game result to the database.
    """
    data = request.get_json()

    new_result = GameResult(
        user_id=data['user_id'],
        game_type=data['game_type'],
        score=data['score']
    )

    db.session.add(new_result)
    db.session.commit()

    return jsonify({'message': 'Game result saved', 'id': new_result.id}), 201

@results_bp.route('/results', methods=['GET'])
def get_results() -> Response:
    """
    Get a user's game results, with possibility to filter it by:
    game type, date range, and score range.
    """
    user_id = request.args.get('user_id')
    game_type = request.args.get('game_type')
    date_from = request.args.get('date_from')
    date_to = request.args.get('date_to')
    min_score = request.args.get('min_score')
    max_score = request.args.get('max_score')

    query = GameResult.query.filter_by(user_id=user_id)

    if game_type:
        query = query.filter(GameResult.game_type == game_type)
    if date_from:
        query = query.filter(GameResult.timestamp >= date_from)
    if date_to:
        query = query.filter(GameResult.timestamp <= date_to)
    if min_score:
        query = query.filter(GameResult.score >= float(min_score))
    if max_score:
        query = query.filter(GameResult.score <= float(max_score))

    results = query.all()

    return jsonify([{
        'id': r.id,
        'game_type': r.game_type,
        'score': r.score,
        'timestamp': r.timestamp
    } for r in results])

@results_bp.route('/results/<int:id>', methods=['GET'])
def get_result(id: int) -> Response:
    """
    Retrieve a single game result by its ID.
    """
    result = GameResult.query.get_or_404(id)

    return jsonify({
        'id': result.id,
        'game_type': result.game_type,
        'score': result.score,
        'timestamp': result.timestamp
    })

@results_bp.route('/results/<int:id>', methods=['DELETE'])
def delete_result(id: int) -> Response:
    """
    Delete a single game result by its ID.
    """
    result = GameResult.query.get_or_404(id)

    db.session.delete(result)
    db.session.commit()

    return jsonify({'message': 'Result deleted'})
