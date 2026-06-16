from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from groq import Groq
import os 
from dotenv import User ,GameResult, Feedback
from extensions import db

load_dotenv()
load_db()

def general_data(username):
    user=User.query.get(username)
    return{
        'age':user.age,
        'gender':user.gender,
        'computer_experience':user.computer_experience,
        'profession':user.profesion
    }

def game_data(id):
    return GameResult.query.filter_by(user_id=id).all()

def feedback_data(id):
    return Feedback.query.filter_by(user_id=id).all()

def feedback_groq(username, id):

    userdata=general_data(username=username)
    usergamedata=game_data(id=id)
    userfeedback=feedback_data(id)
    question=("For an user that has the attached game history and information how can they further improve?")
    prompt=f"{question}{userdata}{usergamedata}{userfeedback}"

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ])
    return (response.choices[0].message.content)


    

