
import redis

# 1. Connect to Redis
r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

try:
    # 2. Check connection
    print("Redis connected:", r.ping())

    # 3. Store data
    r.set("username", "Devesh")
    r.set("role", "AI Engineer")

    # 4. Retrieve data
    username = r.get("username")
    role = r.get("role")

    print("Username:", username)
    print("Role:", role)

    # 5. Check whether a key exists
    print("Username exists:", r.exists("username"))

    # 6. Delete a key
    r.delete("role")

    print("Role after deletion:", r.get("role"))

finally:
    # 7. Close the connection
    r.close()
