# Redis & Celery with FastAPI — Hands-on Learning Sprint

A hands-on backend development project exploring **Redis, Celery, and FastAPI** through practical implementations, experiments, and integrations.

The goal of this project was to understand how Redis works as an in-memory data store, how FastAPI can use Redis for caching, and how Celery enables asynchronous background task processing using Redis as its message broker and result backend.

Rather than just studying concepts, I implemented and tested each feature independently.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Building REST APIs |
| Redis | In-memory data store, caching, message broker and result backend |
| Celery | Asynchronous background task processing |
| redis-py | Python integration with Redis |
| Docker | Running Redis locally |
| Pydantic | Request validation |
| PostgreSQL | Practised separately in backend development; not integrated into this sprint |

## Project Highlights

### 1. Redis Fundamentals

Explored Redis commands and its core data structures using Redis CLI.

Topics covered:

- Redis server and client architecture
- Key-value storage
- Strings
- Lists
- Sets
- Hashes
- Key expiration and TTL
- Basic Redis database operations

### 2. Python + Redis Integration

Connected Python applications to Redis using `redis-py`.

Implemented:

- Redis client configuration
- Storing and retrieving data
- JSON serialization and deserialization
- Synchronous Redis operations
- Asynchronous Redis operations using `redis.asyncio`
- Connection cleanup

### 3. FastAPI + Redis Caching

Built a mini caching application using FastAPI, Redis and an external API.

Implemented:

- Cache-aside pattern
- External API data retrieval
- JSON-based cache storage
- Cache hit and cache miss handling
- TTL-based cache expiration
- Asynchronous Redis and HTTP client integration
- Basic API error handling

The application checks Redis before requesting external data. If cached data exists, it returns the cached response; otherwise, it fetches the data and stores it in Redis.

### 4. Celery + Redis Integration

Explored asynchronous task processing using Celery and Redis.

Implemented:

- Celery application configuration
- Redis as the message broker
- Redis as the result backend
- Task registration and discovery
- Background task execution
- Task submission using `.delay()`
- Task execution using Celery workers
- Task ID generation and result retrieval

### 5. FastAPI + Celery Task Manager

Integrated Celery background tasks into a FastAPI application.

Implemented endpoints:

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Application health check |
| `/tasks/add` | POST | Submit an addition task |
| `/tasks/{task_id}` | GET | Retrieve task status and result |

The API submits tasks without waiting for their execution to finish. The Celery worker processes them independently, while the result backend stores their status and results.

### 6. Task Handling and Reliability

Practised important techniques for handling background tasks:

- Exception handling
- Task failure detection
- Task status tracking
- Automatic retries
- Maximum retry attempts
- Exponential backoff
- Task time-limit configuration
- Basic task logging

**Note:** Task time-limit configuration was explored, but enforcement was not verified with the Windows `solo` worker pool used during this sprint.

## Architecture

```text
                 FastAPI
                    |
                    |
              Submit Task
                    |
                    v
              Redis Broker
                    |
                    |
                    v
              Celery Worker
                    |
                    |
              Execute Task
                    |
                    v
            Redis Result Backend
                    |
                    |
                    v
          Retrieve Task Status/Result
                    |
                    v
                 FastAPI
```

Redis is used for two separate responsibilities:

- **Broker (Redis DB 0):** Holds messages waiting to be processed by Celery workers.
- **Result Backend (Redis DB 1):** Stores task states and results.

Redis does not execute the tasks. The Celery worker executes the Python functions.

## Project Structure

```text
fastapi-redis-celery-sprint/
│
├── app/
│   ├── main.py
│   ├── celery_app.py
│   ├── tasks.py
│   │
│   ├── routers/
│   │   └── tasks.py
│   │
│   ├── schemas/
│   │   └── task.py
│   │
│   └── services/
│
├── practice/
│   ├── redis/
│   │   ├── 01_basics.redis
│   │   ├── 02_strings.redis
│   │   ├── 03_lists.redis
│   │   ├── 04_sets.redis
│   │   ├── 05_hashes.redis
│   │   ├── 06_expiration.redis
│   │   ├── 07_python_redis.py
│   │   │
│   │   └── fastapi_caching/
│   │       └── main.py
│   │
│   └── celery/
│
├── test_celery.py
├── test_failure.py
├── test_retry.py
├── test_timeout.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- Docker Desktop
- Git
- Redis running locally through Docker

### 1. Clone the repository

```bash
git clone https://github.com/devesh-cmyk-zok/fastapi-redis-celery-sprint.git

cd fastapi-redis-celery-sprint
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Start Redis using Docker

```powershell
docker run -d --name redis-learning -p 6379:6379 redis
```

If the container already exists, start it instead:

```powershell
docker start redis-learning
```

Verify the connection:

```powershell
docker exec -it redis-learning redis-cli ping
```

Expected output:

```text
PONG
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a reference if your local configuration requires it.

Never commit your actual `.env` file.

### 6. Run the FastAPI application

```powershell
uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the Celery worker

Open a separate terminal from the project root:

```powershell
celery -A app.celery_app:celery_app worker --loglevel=info --pool=solo
```

The `solo` pool was used for local Windows development.

## Learning Outcomes

Through this sprint, I gained practical experience with:

- Redis data structures and in-memory storage.
- Connecting Python applications to Redis.
- Implementing caching in FastAPI.
- Understanding asynchronous task processing.
- Integrating Celery with FastAPI.
- Using Redis as a message broker and result backend.
- Handling task failures and automatic retries.
- Understanding exponential backoff and task reliability.

## What's Next?

The next step is applying these concepts in a practical backend application.

**Upcoming project:** An asynchronous document-processing API built using FastAPI, Redis, Celery and PostgreSQL.

---

**Built as part of my hands-on backend development learning journey.**

GitHub: [devesh-cmyk-zok](https://github.com/devesh-cmyk-zok)
