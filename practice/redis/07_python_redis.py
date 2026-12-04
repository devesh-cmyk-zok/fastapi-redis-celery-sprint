
import redis
import json

# Connect to Redis
r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

try:
    print("Redis connected:", r.ping())

    # Python dictionary
    document = {
        "id": 101,
        "filename": "resume.pdf",
        "status": "processing",
        "pages": 5
    }

    # Convert Python dictionary into JSON string
    json_data = json.dumps(document)

    # Store JSON string in Redis
    r.set("document:101", json_data)

    # Retrieve JSON string from Redis
    stored_data = r.get("document:101")

    # Convert JSON string back into Python dictionary
    retrieved_document = json.loads(stored_data)

    print("Retrieved document:", retrieved_document)
    print("Filename:", retrieved_document["filename"])
    print("Status:", retrieved_document["status"])

finally:
    r.close()

tasks = [
    "upload_pdf",
    "extract_text",
    "save_to_database"
]

json_data = json.dumps(tasks)
r.set("document_tasks", json_data)

retrieved_tasks = json.loads(r.get("document_tasks"))

print(retrieved_tasks)