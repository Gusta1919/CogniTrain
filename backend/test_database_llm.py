import pytest
from unittest.mock import MagicMock, patch
from database_llm import general_data, feedback_data, feedback_groq, game_data


@pytest.fixture
def mock_user():
    user=MagicMock()
    user.age=19
    user.gender="female"
    user.computer_experience="intermidate"
    user.profession="student"
    return user

@pytest.fixture()
def mock_game_results():
    result=MagicMock()
    result.game_type="reaction time"
    result.score=106
    result.timestamp="2026-6-5 9:00"
    result.id=1
    return result

@pytest.fixture
def mock_feedback():
    feedback=MagicMock()
    feedback.feedback_text="Try to pay more attention to the target."
    return feedback

class TestGeneralData:
    @patch ("database_llm.User")
    def test_returns_correct_data(self, mock_user_model, mock_user):
        """Should return a dictionary with gender, age, job, computing experience"""
        mock_user_model.request.get.return_value=mock_user
        result=general_data(1)
        assert result=={'age':19, 'gender':'female', 'computer_experience': 'intermidiate', 'profession':'student'}

    @patch("database_llm.User")
    def test_no_user(self, mock_user_model):
        """Should raise AttributeError if the user doesn't exist in the database"""
        mock_user_model.query.get.return_value=None
        with pytest.raises(AttributeError):
            general_data(999)

class TestGameData:
    @patch("database_llm.GameResult")
    def test_results_list(self, mock_game_model, mock_game_results):
        """Should return a list of game results"""
        mock_game_model.query.filter_by.return_value.all.return_value=[mock_game_results]
        result=game_data(1)
        assert isinstance(result, list)
        assert result[0].game.type=="reaction time"

class TestFeedbackData:
    @patch('database_llm.Feedback')
    def test_returns_feedback_list(self, mock_feedback_model, mock_feedback):
        "Should return the feedback of the user in the form of a list"
        mock_feedback_model.query.filter_by.return_value.all.return_value=[mock_feedback]
        result=feedback_data(1)
        assert isinstance(result, list)
        assert result[0].feedback_text=="Try to pay more attention to the target."

class TestFeedbackGroq:
    @patch("database_llm.db")
    @patch("database_llm.Feedback")
    @patch("database_llm.feedback_data")
    @patch("database_llm.general_data")
    @patch("database_llm.game_data")
    @patch("database_llm.Groq")
    
    def test_returns_groq_feedback(self, mock_feedback, mock_game_result, mock_user, mock_db, mock_feedback_model, mock_general, mock_game, mock_class_groq):
        """should return a non-empty string"""
        mock_general.return_value={'age':19, 'gender':'female', 'computer_experience':'intermidiate', 'profession':'student'}
        mock_game.return_value=[mock_game_result]
        mock_feedback.return_value=[]
        mock_response=MagicMock()
        mock_response.choices[0].message.content="Great job!"
        mock_class_groq.return_value.chat.completion.create.return_value=mock_response

        result =feedback_groq(user_id=1, game_result_id=1)
        assert isinstance(result, str)
        assert len(result)>0

        


