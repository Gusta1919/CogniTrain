from flask.testing import FlaskClient


def test_save_result_success(client: FlaskClient) -> None:
    """Test saving a new game result with valid data."""
    payload = {"user_id": 1, "game_type": "reaction_time", "score": 250.5}
    response = client.post('/results', json=payload)
    assert response.status_code == 201
    assert "id" in response.json