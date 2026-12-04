from fastapi import FastAPI

from app.routers import tasks


app = FastAPI(
    title="FastAPI + Celery Task Manager",
    description="Learning background task processing with Redis and Celery",
    version="1.0.0"
)


app.include_router(tasks.router)


@app.get("/")
def home():
    return {
        "message": "FastAPI + Celery is running!"
    }