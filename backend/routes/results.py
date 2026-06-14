from flask import Blueprint, request, jsonify
from models import GameResult
from extensions import db


results_bp = Blueprint('results', __name__)

# Save a new game to database
@results_bp.route('/results', methods=['POST'])
def save_result():
    data = request.get_json()
    
    new_result = GameResult(
        user_id=data['user_id'],
        game_type=data['game_type'],
        score=data['score']
    )
    
    db.session.add(new_result)
    db.session.commit()
    
    return jsonify({'message': 'Game result saved', 'id': new_result.id}), 201

# Get all game results for a user with optional picked filters
@results_bp.route('/results', methods=['GET'])
def get_results():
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

# Get a specific game played by particullar ID(user)
@results_bp.route('/results/<int:id>', methods=['GET'])
def get_result(id):
    result = GameResult.query.get_or_404(id)
    
    return jsonify({
        'id': result.id,
        'game_type': result.game_type,
        'score': result.score,
        'timestamp': result.timestamp
    })

# Delete a specific game played by particullar ID(user)
@results_bp.route('/results/<int:id>', methods=['DELETE'])
def delete_result(id):
    result = GameResult.query.get_or_404(id)
    
    db.session.delete(result)
    db.session.commit()
    
    return jsonify({'message': 'Result deleted'})
