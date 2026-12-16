"""FastAPI application entry point."""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(
    title="TaskFlow API",
    description="A learning project for building a task management REST API.",
    version="0.1.0",
)

tasks: dict[int, dict[str, str]] = {}
next_task_id = 1


class TaskCreate(BaseModel):
    """Fields required to create a task."""

    title: str
    description: str = ""


class TaskUpdate(BaseModel):
    """Fields that may be changed on an existing task."""

    title: str | None = None
    description: str | None = None


@app.get("/health", tags=["health"], status_code=status.HTTP_200_OK)
def health_check() -> dict[str, str]:
    """Report that the API process is responding."""
    return {"status": "ok"}


@app.get("/tasks", tags=["tasks"], status_code=status.HTTP_200_OK)
def get_tasks() -> dict[int, dict[str, str]]:
    """Retrieve all tasks."""
    return tasks


@app.get("/tasks/{task_id}", tags=["tasks"], status_code=status.HTTP_200_OK)
def get_task(task_id: int) -> dict[str, int | str]:
    """Retrieve a specific task by its ID."""
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, **task}


@app.post("/tasks", tags=["tasks"], status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate) -> dict[str, int | str]:
    """Create a new task."""
    global next_task_id
    task_id = next_task_id
    next_task_id += 1
    task_data = task.model_dump()
    tasks[task_id] = task_data
    return {"id": task_id, **task_data}


@app.patch("/tasks/{task_id}", tags=["tasks"], status_code=status.HTTP_200_OK)
def update_task(task_id: int, updates: TaskUpdate) -> dict[str, int | str]:
    """Update only the fields supplied for an existing task."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[task_id].update(updates.model_dump(exclude_unset=True))
    return {"id": task_id, **tasks[task_id]}


@app.delete("/tasks/{task_id}", tags=["tasks"], status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int) -> None:
    """Delete a task by its ID."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
