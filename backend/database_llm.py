from groq import Groq
import os
from dotenv import load_dotenv
from models import User, GameResult, Feedback
from extensions import db

load_dotenv()

def general_data(user_id):
    user = User.query.get(user_id)
    return {
        'age': user.age,
        'gender': user.gender,
        'computer_experience': user.computer_experience,
        'profession': user.profession
    }

def game_data(user_id):
    return GameResult.query.filter_by(user_id=user_id).all()

def feedback_data(user_id):
    return Feedback.query.filter_by(user_id=user_id).all()

def feedback_groq(user_id, game_result_id):

    userdata = general_data(user_id)
    usergamedata = game_data(user_id)
    userfeedback = feedback_data(user_id)
    question = "For a user that has the attached game history and information how can they further improve?"
    prompt = f"{question}{userdata}{usergamedata}{userfeedback}"

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ])
    feedback_text = response.choices[0].message.content

    new_feedback = Feedback(
        user_id=user_id,
        game_result_id=game_result_id,
        feedback_text=feedback_text
    )
    db.session.add(new_feedback)
    db.session.commit()

    return feedback_text


    

