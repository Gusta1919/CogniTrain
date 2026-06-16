from groq import Groq
import os
from dotenv import load_dotenv
from models import User, GameResult, Feedback
from extensions import db

load_dotenv()

def general_data(user_id)->dict:
   
    """
    Returns the name, age, gender, computer experience and profession from the database
    Args: user_id: the id of the user for which age, gender, computer experience and profession is returned
    Returns: a dictionary that have the keys age, gender, computer experience and profession
    """
    
    user = User.query.get(user_id)
    return {
        'age': user.age,
        'gender': user.gender,
        'computer_experience': user.computer_experience,
        'profession': user.profession
    }

def game_data(user_id)->list[GameResult]:
    
    """
    Returns game data such as games played and performance
    Args:user_id: the id of the user for which the data is retrieved
    Returns: a list that contains all the game results for the specific user
    """
    
    return GameResult.query.filter_by(user_id=user_id).all()

def feedback_data(user_id)->list[Feedback]:
    
    """
    Returns the feedback that the user has previously received
    Args: user_id: the id of the user for which the data is being retrieved
    Returns: a list that contains all the feedback the user has previously received
    """
    
    return Feedback.query.filter_by(user_id=user_id).all()

def feedback_groq(user_id, game_result_id)->str:
    
    """
    Returns the feedback that is received from the llm and adds it to the databse
    Args: user_id: the id of the user for which the data is being retrieved
          game_result_id: the id for the game that feedback is being received on
   Returns: a string that contains the new feedback
    """
    
    userdata = general_data(user_id)
    usergamedata = game_data(user_id)
    userfeedback = feedback_data(user_id)
    prompt = f"""
    You are a cognitive performance coach analyzing a user's results from reaction-time and cognitive skill games the specific type being given in the data set bellow.

    You will receive the following user context:
    Age
    Gender
    Profession
    Computer familiarity (e.g., beginner / intermediate / expert)
    Previous feedback they've received
    Game statistics across all games played (scores, percentiles, trends over time and name of the game)

    Your task: Write a short, personalized improvement tip — maximum 4–5 sentences. 

    Rules:
    Be specific to their actual weak areas based on their statistics and don't give generic advice
    Tailor the tone and vocabulary to ensure that each user understands what the feedback says
    If previous feedback exists, build on it and don't repeat it
    Mention concrete practice techniques they can try outside the games
    Do not get into specifics like listing scores back to the user or explaining what each game measures — just give actionable guidance so they can actually improve
    Sound like a coach, not a report and make sure that you have a friendly demeeanour and you are not agressive
    If the user shows great improvement or they are doing better than the expected average say so.

    --- USER DATA ---
    Age: {userdata['age']}
    Gender: {userdata['gender']}
    Profession: {userdata['profession']}
    Computer familiarity: {userdata['computer_experience']}
    Previous feedback: {[f.feedback_text for f in userfeedback]}
    Game statistics: {[(g.game_type, g.score, g.timestamp) for g in usergamedata]}
    """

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


    

