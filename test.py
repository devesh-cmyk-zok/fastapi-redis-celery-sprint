
import time

from app.tasks import add_numbers


# Submit task
task = add_numbers.delay(10, 20)

print("Task submitted!")
print("Task ID:", task.id)

# Check task status
while not task.ready():
    print("Task is still processing...")
    time.sleep(1)

# Retrieve result
result = task.get()

print("Task Status:", task.status)
print("Task Result:", result)
