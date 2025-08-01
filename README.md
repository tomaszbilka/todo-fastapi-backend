# TodoApp – FastAPI REST API

A simple but complete **todo management** backend written in Python using **FastAPI**. It demonstrates clean architecture, JWT-based authentication, role-based authorisation, migrations with Alembic and a fully automated test-suite.

---

## ✨ Features

- **User authentication** – JSON Web Tokens (access token) + hashed passwords (bcrypt)
- **Role-based access control** – standard users vs. admins
- **CRUD for Todos** – users manage their own tasks, admins see all
- **Change password** endpoint
- **Healthy-check** endpoint
- **OpenAPI & Swagger UI** automatically available at `/docs`
- **PostgreSQL** (default) with SQLAlchemy ORM, SQLite used for unit tests
- **Migrations** handled by Alembic
- **Typed data-validation** with Pydantic v2
- **100 % test coverage** example (pytest, TestClient, fixtures, monkeypatch)

---

## 🛠 Tech Stack

| Purpose             | Library / Tool    |
| ------------------- | ----------------- |
| ASGI framework      | FastAPI           |
| ASGI server         | Uvicorn           |
| ORM                 | SQLAlchemy        |
| Auth & hashing      | jose, passlib     |
| Settings management | pydantic-settings |
| DB migrations       | Alembic           |
| Tests               | pytest, anyio     |

---

## 🚀 Quick Start

### 1. Clone & create virtualenv

```bash
$ git clone https://github.com/<YOUR-GH-USER>/<REPO>.git
$ cd todo-fastapi-backend
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```ini
SECRET_KEY=...
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DB_USER=...
DB_PASSWORD=...
DB_HOST=localhost
DB_PORT=5432
DB_NAME=...
```

### 3. Start PostgreSQL (Docker)

```bash
$ docker run -d --name todo-postgres -e POSTGRES_USER=<user_name> \
           -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=<todo_db_name> \
           -p 5432:5432 postgres:15
```

### 4. Run migrations

```bash
$ alembic upgrade head
```

### 5. Launch the API

```bash
$ uvicorn src.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for the interactive documentation.

---

## 🧪 Running Tests

SQLite is used in-memory for blazing-fast tests.

```bash
$ pytest -s -vv
```

---

## 📖 API Overview (selected endpoints)

| Method | Path                    | Description             |
| ------ | ----------------------- | ----------------------- |
| POST   | `/auth/token`           | Obtain JWT access token |
| GET    | `/todos/`               | List current user todos |
| POST   | `/todos/`               | Create todo             |
| GET    | `/todos/{id}`           | Retrieve todo           |
| PUT    | `/todos/{id}`           | Update todo             |
| DELETE | `/todos/{id}`           | Delete todo             |
| GET    | `/admin/todo`           | Admin – list all todos  |
| DELETE | `/admin/todo/{id}`      | Admin – delete any todo |
| GET    | `/user/`                | Get own user profile    |
| PUT    | `/user/change_password` | Change own password     |

Full schema available in Swagger UI / OpenAPI JSON.

---

## 🏗 Project Structure

```
.
├── src/
│   ├── auth/        # auth & security helpers
│   ├── routers/     # API route modules
│   ├── schemas/     # Pydantic models (requests / responses)
│   ├── test/        # pytest suite (uses SQLite)
│   ├── models.py    # SQLAlchemy models
│   ├── database.py  # DB session & engine
│   ├── config.py    # Settings via env variables
│   └── main.py      # FastAPI application
└── README.md
```

---

## 🗄 Alembic Commands

```bash
# create new revision
aalembic revision -m "add phone_number column"
# apply migrations
aalembic upgrade head
```

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 🙋‍♂️ Author

Created by [Shelby](https://github.com/tomaszbilka) – feel free to reach out! 🚀
