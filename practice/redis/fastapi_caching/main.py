
from contextlib import asynccontextmanager

import httpx
import redis.asyncio as redis

from fastapi import FastAPI, Request


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create Redis connection
    app.state.redis = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True
    )

    # Create HTTP client
    app.state.http_client = httpx.AsyncClient()

    yield

    # Close connections
    await app.state.redis.aclose()
    await app.state.http_client.aclose()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {"message": "FastAPI Redis Caching API is running"}


@app.get("/posts")
async def get_posts(request: Request):

    # Get Redis and HTTP clients
    redis_client = request.app.state.redis
    http_client = request.app.state.http_client

    # Check Redis cache
    cached_data = await redis_client.get("posts")

    if cached_data:
        return {
            "source": "Redis Cache",
            "data": __import__("json").loads(cached_data)
        }

    # Cache miss: fetch data from external API
    response = await http_client.get(
        "https://jsonplaceholder.typicode.com/posts",
        timeout=10.0
    )

    response.raise_for_status()

    data = response.json()

    # Store response in Redis for 60 seconds
    import json

    await redis_client.set(
        "posts",
        json.dumps(data),
        ex=60
    )

    return {
        "source": "External API",
        "data": data
    }
