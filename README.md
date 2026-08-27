# 🔐 FastAPI Task Manager (JWT Auth + CRUD)

Ek full **Backend REST API** — user registration/login (JWT authentication),
aur tasks ke liye CRUD operations, SQLite database ke saath. Swagger docs
auto-generate hote hain.

## 🚀 Features
- User **register/login** with hashed passwords (bcrypt)
- **JWT token-based authentication**
- Task **CRUD** (Create, Read, Update, Delete) — sirf apne tasks access kar sakte ho
- Auto-generated **Swagger UI** docs (`/docs`)
- **Pytest** test suite included

## 🛠️ Tech Stack
Python, FastAPI, SQLAlchemy, SQLite, JWT (python-jose), Passlib (bcrypt), Pytest

## 📦 Installation
```bash
pip install -r requirements.txt
```

## ▶️ Usage
```bash
# Server start karo
uvicorn main:app --reload

# Docs kholo browser mein
# http://127.0.0.1:8000/docs
```

### API Flow
```bash
# 1. Register
curl -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username": "raj", "password": "mypassword123"}'

# 2. Login (get JWT token)
curl -X POST http://127.0.0.1:8000/token \
  -d "username=raj&password=mypassword123"

# 3. Create task (token use karke)
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Authorization: Bearer <YOUR_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI", "description": "Build a demo API"}'
```

## 🧪 Testing
```bash
pytest -v
```

## 📁 Project Structure
```
02-fastapi-task-manager/
├── main.py         # API routes
├── database.py     # SQLAlchemy models
├── schemas.py      # Pydantic request/response models
├── auth.py         # JWT + password hashing logic
├── test_main.py    # Pytest tests
├── requirements.txt
├── README.md
└── DETAILS.md       # Usage, limitations aur security warnings
```

## ⚠️ Security Note
Production mein deploy karne se pehle `DETAILS.md` zaroor padhein —
`SECRET_KEY` ko environment variable se set karna zaroori hai.
