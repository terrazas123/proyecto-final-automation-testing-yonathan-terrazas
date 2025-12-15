import requests

def test_get_users():
    url = "https://reqres.in/api/users?page=2"
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()

    assert "data" in data
    assert len(data["data"]) > 0

def test_create_user():
    url = "https://reqres.in/api/users"
    payload = {
        "name": "Yonathan",
        "job": "QA Automation"
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201
    data = response.json()

    assert data["name"] == "Yonathan"
    assert data["job"] == "QA Automation"


def test_delete_user():
    url = "https://reqres.in/api/users/2"
    response = requests.delete(url)

    assert response.status_code == 204
