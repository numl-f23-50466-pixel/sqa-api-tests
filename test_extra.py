import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_extra_get_post_1():
    response = requests.get(f"{BASE}/posts/1", timeout=10)
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_extra_create_post():
    data = {"title": "lab14", "body": "ci test", "userId": 1}
    response = requests.post(f"{BASE}/posts", json=data, timeout=10)
    assert response.status_code == 201
    assert response.json()["title"] == "lab14"
