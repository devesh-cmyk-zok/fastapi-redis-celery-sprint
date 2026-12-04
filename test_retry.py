from app.tasks import retry_example


task = retry_example.delay()

print("Task submitted!")
print("Task ID:", task.id)