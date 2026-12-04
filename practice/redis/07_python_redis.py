
import asyncio
import redis.asyncio as redis


async def main():

    # Connect to Redis asynchronously
    r = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True
    )

    try:
        # Check connection
        print("Redis connected:", await r.ping())

        # Store data
        await r.set("username", "Devesh")
        await r.set("role", "AI Engineer")

        # Retrieve data
        username = await r.get("username")
        role = await r.get("role")

        print("Username:", username)
        print("Role:", role)

        # Check whether key exists
        exists = await r.exists("username")
        print("Username exists:", exists)

        # Delete a key
        await r.delete("role")

        print("Role after deletion:", await r.get("role"))

    finally:
        # Close asynchronous connection
        await r.aclose()


if __name__ == "__main__":
    asyncio.run(main())
