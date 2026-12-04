
import time

from app.celery_app import celery_app


@celery_app.task
def add_numbers(a, b):

    print("Task started!")

    time.sleep(5)

    result = a + b

    print("Task completed!")

    return result
