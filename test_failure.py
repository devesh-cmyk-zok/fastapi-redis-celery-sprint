from app.tasks import divide_numbers


task = divide_numbers.delay(10, 0)

print("Task submitted!")
print("Task ID:", task.id)

# Wait for completion without raising the task exception
task.get(propagate=False)

# Check result
print("Task Status:", task.status)

if task.failed():
    print("Task Error:", task.result)