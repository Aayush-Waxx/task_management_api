# Simple FastAPI Task Management API

A deliberately simple FastAPI project with:

- User registration
- Username/password login
- JWT access tokens
- JWT refresh tokens
- Protected task CRUD
- Each task is associated with a user by `user_id`
- SQLAlchemy + SQLite by default

## Folder structure

```text
task_management_api/
├── app/
│   ├── core/
│   │   └── security.py
│   ├── models/
│   │   ├── task.py
│   │   └── user.py
│   ├── routers/
│   │   ├── auth.py
│   │   └── tasks.py
│   ├── schemas/
│   │   ├── auth.py
│   │   └── task.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   └── main.py
├── .env.example
├── requirements.txt
└── README.md
```

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open Swagger UI:

`http://127.0.0.1:8000/docs`

## Endpoints

### Auth

- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/refresh`

### Tasks

- `POST /tasks/`
- `GET /tasks/`
- `GET /tasks/{task_id}`
- `PUT /tasks/{task_id}`
- `DELETE /tasks/{task_id}`

