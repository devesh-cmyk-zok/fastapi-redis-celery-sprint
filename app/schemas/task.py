from pydantic import BaseModel


class AddTaskRequest(BaseModel):
    a: int
    b: int