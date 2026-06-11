# Project Context — CogniTrain (Group 5)

## What we are building
A cognitive training web application where users can test and improve their mental capabilities through mini-games, and receive AI-generated personalized feedback based on their performance and demographic data.

---

## Tech Stack

### Backend
- **Python** — main backend language
- **Flask** — REST API framework
- **SQLAlchemy** — ORM for database interaction (no raw SQL)
- **SQLite** — database (single file: `database.db`)
- **Flask-Login** — user session/account management
- **Werkzeug** — password hashing
- **Groq API (Llama 3)** — external API for AI-generated feedback
- **Pytest** — testing framework

### Frontend
- **HTML, CSS, JavaScript** — basic frontend
- **Chart.js** — for visualizations and progress graphs

### Development
- **Git & GitHub** — version control, each member works on their own branch
- **Virtual environment (venv)** — isolated Python environment
- **requirements.txt** — all dependencies listed

---

## Architecture
- Frontend and backend are **split into separate applications**
- All communication between frontend and backend happens via **RESTful API calls** (fetch() in JS → Flask endpoints)
- Backend is **stateless** — no server-side sessions between requests
- Users authenticate via **account-based auth** (username + password)

---

## Database Models

### User
| Field | Type | Notes |
|-------|------|-------|
| id | Integer | Primary key |
| username | String | Required, unique |
| password | String | Hashed with Werkzeug |
| name | String | Optional (from survey) |
| age | Integer | Optional (from survey) |
| gender | String | Optional (from survey) |
| profession | String | Optional (from survey) |
| computer_experience | String | Optional (from survey) |
| created_at | DateTime | Auto |

### GameResult
| Field | Type | Notes |
|-------|------|-------|
| id | Integer | Primary key |
| user_id | Integer | Foreign key → User |
| game_type | String | 'reaction_time', 'memory_sequence', 'typing_speed' |
| score | Float | e.g. milliseconds, wpm, accuracy |
| timestamp | DateTime | Auto |

### Feedback
| Field | Type | Notes |
|-------|------|-------|
| id | Integer | Primary key |
| user_id | Integer | Foreign key → User |
| game_result_id | Integer | Foreign key → GameResult |
| feedback_text | String | Response from Groq API |
| created_at | DateTime | Auto |

---

## API Endpoints

### Users
- `POST /users` — register new user (create account)
- `GET /users/<id>` — get user profile
- `PUT /users/<id>` — update user profile/survey info
- `DELETE /users/<id>` — delete user account

### Auth
- `POST /login` — login
- `POST /logout` — logout

### Game Results
- `POST /results` — save a game result after playing
- `GET /results` — get all results for logged-in user (supports filters)
- `GET /results/<id>` — get a specific result
- `DELETE /results/<id>` — delete a specific result

### Feedback
- `GET /feedback/<user_id>` — trigger Groq API call, get personalized feedback
- `GET /feedback/history/<user_id>` — get past feedback messages

### Query/Filters (minimum 3 required)
`GET /results` supports these query parameters:
- `?game_type=reaction_time` — filter by game type
- `?date_from=2024-01-01&date_to=2024-12-31` — filter by date range
- `?min_score=100&max_score=500` — filter by score range

---

## Core Features

### 1. User Registration & Login
- User creates account with username + password
- Optional onboarding survey: name, age, gender, profession, computer experience
- Skipping survey is allowed — feedback will be less personalized
- Passwords hashed with Werkzeug before storing

### 2. Mini-Games (3 games)
- **Reaction Time Test** — box turns green, click as fast as possible, score in ms
- **Memory Sequence** — remember and repeat a sequence of items
- **Typing Speed Test** — type a given text as fast and accurately as possible, score in WPM

### 3. Personalized AI Feedback (Groq API)
- After playing, user can click a button to get feedback
- Backend sends score + user profile + demographic benchmarks to Groq (Llama 3)
- Groq returns personalized tips and analysis
- Response is cleaned/enriched before sending to frontend
- Feedback is stored in database for history

### 4. Demographic Benchmarks (External Data)
- Static JSON dataset of average scores by age group and gender
- Used to compare user performance against their demographic
- Example: average reaction time for males aged 18-25 is 284ms
- This data is combined with Groq response before returning to frontend

### 5. Progress Tracking
- Users can view their game history
- Chart.js graphs showing performance over time per game
- Percentile ranking compared to demographic group

### 6. CRUD Operations
- **Create** — register account, save game result
- **Read** — view profile, view game history, view feedback
- **Update** — edit profile/survey info
- **Delete** — delete account, delete individual game results

---

## RESTful Rules to Follow
- Endpoints use **nouns** not verbs (`/users` not `/createUser`)
- Correct HTTP methods:
  - `GET` — retrieve data
  - `POST` — create new data
  - `PUT` — update existing data
  - `DELETE` — delete data
- API is **stateless** — no state stored between requests
- All responses in **JSON format**

---

## Testing (TDD Approach)
- Tests are written **before** implementation using Pytest
- Every endpoint must have tests for:
  - **Success case** — normal valid input
  - **Failure case** — invalid/missing input
  - **Edge case** — empty fields, negative numbers, etc.
- Groq API calls are **mocked** in tests (no real API calls during testing)
- Both **unit tests** (single function) and **integration tests** (full flow) required

---

## Security
- Passwords are never stored as plain text (Werkzeug hashing)
- Groq API key stored in **environment variable** — never hardcoded
- All sensitive config via `.env` file (not committed to Git)

---

## Project Structure
```
project/
├── backend/
│   ├── app.py              # Flask app entry point
│   ├── models.py           # SQLAlchemy database models
│   ├── routes/
│   │   ├── users.py        # User endpoints
│   │   ├── results.py      # Game result endpoints
│   │   └── feedback.py     # Feedback/Groq endpoints
│   ├── services/
│   │   ├── groq_service.py # Groq API integration
│   │   └── benchmark.py    # Demographic benchmark data
│   ├── tests/
│   │   ├── test_users.py
│   │   ├── test_results.py
│   │   └── test_feedback.py
│   ├── benchmarks.json     # Static demographic benchmark data
│   ├── .env                # API keys (not committed to Git)
│   └── requirements.txt
├── frontend/
│   ├── index.html          # Home page with games menu
│   ├── register.html       # Registration + survey
│   ├── login.html          # Login page
│   ├── reaction_time.html  # Reaction time game
│   ├── memory.html         # Memory sequence game
│   ├── typing.html         # Typing speed game
│   ├── history.html        # Game history + filters + charts
│   └── profile.html        # User profile + feedback button
└── README.md
```

---

## Code Standards
- All functions must have **type hints** for parameters and return values
- All functions, classes, and modules must have **docstrings**
- Clean, readable, well-refactored code
- No hardcoded secrets or API keys

---

## Deadline
Backend + tests must be pushed to GitHub main branch and released by **June 16th 23:59**.
