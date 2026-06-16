# CogniTrain

A website for training reaction time, memory, and typing speed among other skills.
You play a game, your score gets saved, and you receive AI (Groq/Llama 3)
based feedback based on how you're doing.

## What's in here

**backend/**
- `app.py` — builds the Flask app and conects everything 
- `extensions.py` — the database and login manager, kept separate to avoid import issues
- `models.py` — the 3 database tables: User, GameResult, Feedback
- `auth.py` — checks if a password is week 
- `database_llm.py` — pulls a user's data and asks Groq for personalised feedback
- `routes/` — all the actual endpoints, split by topic (results, users, feedback, profile)
- `test_*.py` + `conftest.py` — the test suite
- `.env` — your secret keys, never committed to git

**frontend/**
- `index.html`, `login.html`, `register.html`, `profile.html`, `history.html` — pages
- `reaction_time.html`, `memory.html`, `typing.html` — the games
- `style.css` — shared styling for every page

**data/**
- `weekpassdata.json` — list of common weak passwords, used to reject them on signup

## Running the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your own values:
```bash
cp .env.example .env
```
```
GROQ_API_KEY=your_groq_key       # get a free one at console.groq.com
SECRET_KEY=any_random_string     # just needs to exist, can be anything
```

Then just run it:
```bash
python app.py
```

It starts on `http://127.0.0.1:5000` and sets up the database by itself the first time.

## Running tests

```bash
pytest -v
```

## Trying it out in the browser

Flask alone only serves the API, not the pages. So:

1. Keep Flask running (`python app.py`).
2. In VS Code, right-click a file in `frontend/` (like `index.html`) → **Open with Live Server**.
3. That opens the page on `http://127.0.0.1:5500`, and it'll talk to your Flask backend automatically.

Register, log in, play a game, and check your history/feedback like a real user would.