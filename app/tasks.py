import time

from app.celery_app import celery_app


@celery_app.task
def add_numbers(a, b):

    print("Task started!")

    time.sleep(5)

    result = a + b

    print("Task completed!")

    return result


@celery_app.task
def divide_numbers(a, b):

    print("Division task started!")

    result = a / b

    return result

@celery_app.task(bind=True, max_retries=3, default_retry_delay=5)
def retry_example(self):

    try:

        print("Attempt:", self.request.retries + 1)

        # Simulate a temporary failure
        raise Exception("External service unavailable")

    except Exception as error:

        print("Task failed. Retrying...")

        raise self.retry(exc=error)

@celery_app.task(
    soft_time_limit=10,
    time_limit=15
)
def slow_task():

    print("Task started!")

    time.sleep(30)

    return "Task completed!"