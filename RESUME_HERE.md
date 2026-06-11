# Where we left off — CogniTrain Backend Setup

## What's done so far

- `backend/` folder created
- Virtual environment created at `backend/venv/`
- All packages installed via `requirements.txt`
- `backend/app.py` created with:
  - Flask, SQLAlchemy, LoginManager imports
  - `db` and `login_manager` initialized
  - `create_app()` function with app config
  - `if __name__ == '__main__'` block to run the server
- Flask server tested and confirmed working on http://127.0.0.1:5000

---

## What to do next

### 1. Create `models.py` (we were just about to start this)
This file defines the database tables. Three models to build:
- `User` — stores account info + survey data
- `GameResult` — stores scores from each game
- `Feedback` — stores AI feedback responses

### 2. Create the routes
- `backend/routes/users.py` — register, get profile, update, delete
- `backend/routes/results.py` — save and get game results
- `backend/routes/feedback.py` — get AI feedback from Groq

### 3. Create services
- `backend/services/groq_service.py` — talks to Groq AI API
- `backend/services/benchmark.py` — demographic comparison data

### 4. Write tests
- `backend/tests/test_users.py`
- `backend/tests/test_results.py`
- `backend/tests/test_feedback.py`

### 5. Create `.env` file
Stores the Groq API key securely (never committed to Git)

---

## Project structure so far

```
backend/
├── venv/               ← virtual environment (never commit this)
├── app.py              ← DONE
├── models.py           ← NEXT
└── requirements.txt    ← DONE
```

---

## Reminder

You write all the code yourself. Claude explains what to write and why.
To activate the virtual environment each time you open a new terminal:
```
cd /Users/gusta/Documents/Courses_VU/applied_programming_project\ /backend
source venv/bin/activate
```
