import requests

BASE = "https://jsonplaceholder.typicode.com"
NEW_POST = {"title": "SQA lab", "body": "post test", "userId": 1}


def test_create_post_returns_201():
    response = requests.post(f"{BASE}/posts", json=NEW_POST, timeout=10)
    assert response.status_code == 201


def test_create_post_returns_new_id():
    response = requests.post(f"{BASE}/posts", json=NEW_POST, timeout=10)
    assert response.json()["id"] == 101


def test_create_post_echoes_sent_data():
    response = requests.post(f"{BASE}/posts", json=NEW_POST, timeout=10)
    body = response.json()
    assert body["title"] == NEW_POST["title"]
    assert body["body"] == NEW_POST["body"]
    assert body["userId"] == NEW_POST["userId"]
