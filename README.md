# Task API

REST API built with FastAPI, PostgreSQL, and Redis.

## Stack

- **FastAPI** — web framework
- **PostgreSQL** — database
- **Redis** — caching layer
- **Docker** — containerization
- **JWT** — authentication

## Architecture

```
client
  │
  ▼
FastAPI (port 8000)
  ├── /auth  →  PostgreSQL (register, login)
  └── /tasks →  Redis cache → PostgreSQL
```

## Getting started

```bash
# 1. Clone the repo
git clone https://github.com/your-username/task-api.git
cd task-api

# 2. Create .env
cp .env.example .env

# 3. Start
docker-compose up --build
```

API available at `http://localhost:8000`
Docs at `http://localhost:8000/docs`

## Environment variables

```env
DATABASE_URL=postgresql://marc:secret@postgres:5432/pleiful
REDIS_URL=redis://redis:6379
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Endpoints

### Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Create account |
| POST | `/auth/login` | Get JWT token |

### Tasks

All task endpoints require `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks/` | List tasks (cached) |
| GET | `/tasks/{id}` | Get task by ID (cached) |
| POST | `/tasks/` | Create task |
| PUT | `/tasks/{id}` | Update task |
| DELETE | `/tasks/{id}` | Delete task |

## Caching

`GET /tasks/` and `GET /tasks/{id}` are cached in Redis for 60 seconds per user. Cache is invalidated automatically on create, update, and delete.