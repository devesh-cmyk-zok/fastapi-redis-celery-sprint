from app.tasks import slow_task

task = slow_task.delay()

print("Task submitted!")
print("Task ID:", task.id)