import json
from contextlib import asynccontextmanager

import httpx
import redis.asyncio as redis

from fastapi import FastAPI, HTTPException, Request


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Redis connection
    app.state.redis = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True
    )

    # HTTP client connection
    app.state.http_client = httpx.AsyncClient(
        timeout=10.0
    )

    yield

    # Close connections
    await app.state.redis.aclose()
    await app.state.http_client.aclose()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {
        "message": "FastAPI Redis Caching API is running"
    }


@app.get("/posts")
async def get_posts(request: Request):

    redis_client = request.app.state.redis
    http_client = request.app.state.http_client

    # Check Redis cache
    cached_data = await redis_client.get("posts")

    if cached_data is not None:
        return {
            "source": "Redis Cache",
            "data": json.loads(cached_data)
        }

    # Cache miss: Fetch from external API
    try:
        response = await http_client.get(
            "https://jsonplaceholder.typicode.com/posts"
        )

        response.raise_for_status()

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="External API is unavailable"
        )

    data = response.json()

    # Store data in Redis for 60 seconds
    await redis_client.set(
        "posts",
        json.dumps(data),
        ex=60
    )

    return {
        "source": "External API",
        "data": data
    }