import pytest

from app.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    return app.test_client()


def test_healthcheck(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_and_list_tasks(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Estudar DevOps", "description": "Revisar CI e Terraform"},
    )

    assert create_response.status_code == 201
    created = create_response.get_json()
    assert created["id"] == 1
    assert created["title"] == "Estudar DevOps"
    assert created["completed"] is False

    list_response = client.get("/tasks")
    assert list_response.status_code == 200
    tasks = list_response.get_json()
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1


def test_update_task(client):
    created = client.post("/tasks", json={"title": "Task inicial"}).get_json()

    update_response = client.put(
        f"/tasks/{created['id']}",
        json={"title": "Task atualizada", "completed": True},
    )

    assert update_response.status_code == 200
    updated = update_response.get_json()
    assert updated["title"] == "Task atualizada"
    assert updated["completed"] is True


def test_delete_task(client):
    created = client.post("/tasks", json={"title": "Task temporaria"}).get_json()

    delete_response = client.delete(f"/tasks/{created['id']}")
    assert delete_response.status_code == 204

    get_response = client.get(f"/tasks/{created['id']}")
    assert get_response.status_code == 404


def test_create_task_without_title_returns_400(client):
    response = client.post("/tasks", json={"description": "Sem titulo"})
    assert response.status_code == 400
