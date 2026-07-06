# StemQuest Backend

A STEM-focused quiz platform backend built with **FastAPI** and **MongoDB** (via Motor async driver).

## 🚀 Tech Stack

- **Framework**: FastAPI
- **Database**: MongoDB (via `motor` async driver)
- **Auth**: JWT (python-jose) + bcrypt (passlib)
- **Validation**: Pydantic v2

## 📁 Project Structure

```
stemquest-backend/
├── app/
│   ├── core/
│   │   ├── config.py        # Settings loaded from .env
│   │   ├── database.py      # MongoDB Motor connection
│   │   └── security.py      # Password hash + JWT helpers
│   ├── models/              # MongoDB document models
│   │   ├── user.py
│   │   ├── quiz.py
│   │   ├── badge.py
│   │   └── leaderboard.py
│   ├── schemas/             # Pydantic request/response schemas
│   │   ├── user_schema.py
│   │   ├── quiz_schema.py
│   │   └── auth_schema.py
│   ├── services/            # Business logic
│   │   ├── auth_service.py
│   │   └── quiz_service.py
│   ├── routes/              # API endpoints
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── quizzes.py
│   │   ├── badges.py
│   │   └── leaderboard.py
│   ├── utils/
│   │   ├── token.py         # FastAPI auth dependency
│   │   └── helpers.py       # Utility functions
│   └── main.py              # App entry point
├── .env                     # Environment variables (not committed)
└── requirements.txt
```

## ⚙️ Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure environment
Edit `.env` and set your MongoDB URI:
```
MONGO_URI=mongodb://localhost:27017
DB_NAME=stemquest
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 3. Run the server
```bash
uvicorn app.main:app --reload
```

### 4. Explore the API
Open [http://localhost:8000/docs](http://localhost:8000/docs) in your browser.

## 📌 API Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/auth/register` | Register new user | No |
| POST | `/auth/login` | Login (get JWT token) | No |
| GET | `/users/me` | Current user profile | Yes |
| POST | `/quizzes/` | Create quiz | Admin only |
| GET | `/quizzes/` | List all quizzes | Yes |
| GET | `/quizzes/{id}` | Get quiz by ID | Yes |
| POST | `/quizzes/{id}/submit` | Submit quiz answers | Yes |
| GET | `/badges/` | List all badges | Yes |
| GET | `/users/me/badges` | My earned badges | Yes |
| GET | `/leaderboard/` | Top users by score | Yes |
| GET | `/health` | Health check | No |
