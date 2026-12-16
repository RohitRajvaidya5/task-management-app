


import pytest
from fastapi.testclient import TestClient

import app.main as main

app = main.app
tasks = main.tasks


@pytest.fixture(autouse=True)
def clear_tasks():
    main.next_task_id = 1
    tasks.clear()
    yield
    main.next_task_id = 1
    tasks.clear()

client = TestClient(app)


def test_get_tasks_returns_empty_dict() -> None:
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == {}


def test_create_task_returns_created_task() -> None:
    task_data = {"title": "Test Task", "description": "This is a test task."}
    response = client.post("/tasks", json=task_data)

    assert response.status_code == 201
    response_data = response.json()
    assert "id" in response_data
    assert response_data["title"] == task_data["title"]
    assert response_data["description"] == task_data["description"]


def test_created_tasks_have_distinct_ids() -> None:
    first = client.post("/tasks", json={"title": "First"})
    second = client.post("/tasks", json={"title": "Second"})

    assert first.status_code == 201
    assert second.status_code == 201
    assert first.json()["id"] != second.json()["id"]


def test_get_task_returns_created_task() -> None:
    task_data = {"title": "Test Task", "description": "This is a test task."}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    response_data = response.json()
    assert response_data["id"] == task_id
    assert response_data["title"] == task_data["title"]
    assert response_data["description"] == task_data["description"]


def test_get_task_returns_404_for_nonexistent_task() -> None:
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_update_task_returns_updated_task() -> None:
    task_data = {"title": "Test Task", "description": "This is a test task."}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]

    update_data = {"title": "Updated Task"}
    response = client.patch(f"/tasks/{task_id}", json=update_data)

    assert response.status_code == 200
    response_data = response.json()
    assert response_data["id"] == task_id
    assert response_data["title"] == update_data["title"]
    assert response_data["description"] == task_data["description"]


def test_update_task_returns_404_for_nonexistent_task() -> None:
    update_data = {"title": "Updated Task"}
    response = client.patch("/tasks/999", json=update_data)

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_delete_task_returns_204_and_task_is_gone() -> None:
    create_response = client.post("/tasks", json={"title": "Delete me"})
    task_id = create_response.json()["id"]

    delete_response = client.delete(f"/tasks/{task_id}")

    assert delete_response.status_code == 204
    assert delete_response.content == b""
    assert client.get(f"/tasks/{task_id}").status_code == 404


def test_delete_task_returns_404_for_nonexistent_task() -> None:
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_get_tasks_returns_all_created_tasks() -> None:
    task_data_1 = {"title": "Task 1", "description": "First task."}
    task_data_2 = {"title": "Task 2", "description": "Second task."}

    client.post("/tasks", json=task_data_1)
    client.post("/tasks", json=task_data_2)

    response = client.get("/tasks")

    assert response.status_code == 200

    response_data = response.json()

    assert len(response_data) == 2

    assert any(
        task["title"] == task_data_1["title"]
        for task in response_data.values()
    )

    assert any(
        task["title"] == task_data_2["title"]
        for task in response_data.values()
    )
