from fastapi import APIRouter

from app.schemas.task import AddTaskRequest
from app.tasks import add_numbers
from app.celery_app import celery_app


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post("/add")
def create_add_task(request: AddTaskRequest):

    task = add_numbers.delay(request.a, request.b)

    return {
        "task_id": task.id,
        "status": "PENDING"
    }


@router.get("/{task_id}")
def get_task_status(task_id: str):

    task = celery_app.AsyncResult(task_id)

    response = {
        "task_id": task_id,
        "status": task.status
    }

    if task.successful():
        response["result"] = task.result

    elif task.failed():
        response["error"] = str(task.result)

    return response