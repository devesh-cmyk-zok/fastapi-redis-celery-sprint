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

@celery_app.task(
    bind=True,
    max_retries=3
)
def retry_example(self):

    try:

        attempt = self.request.retries + 1

        print("Attempt:", attempt)

        if attempt < 3:
            raise ConnectionError("External service unavailable")

        print("External service recovered!")

        return "Task completed successfully!"

    except ConnectionError as error:

        print("Task failed. Retrying...")

        raise self.retry(
            exc=error,
            countdown=2 ** (self.request.retries + 1)
        )

@celery_app.task(
    soft_time_limit=10,
    time_limit=15
)
def slow_task():

    print("Task started!")

    time.sleep(30)

    return "Task completed!"