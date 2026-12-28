import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_get_all_posts_returns_200():
    response = requests.get(f"{BASE}/posts", timeout=10)
    assert response.status_code == 500


def test_get_all_posts_returns_100_items():
    response = requests.get(f"{BASE}/posts", timeout=10)
    assert len(response.json()) == 100


def test_get_single_post_has_correct_id():
    response = requests.get(f"{BASE}/posts/1", timeout=10)
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_post_has_all_fields():
    response = requests.get(f"{BASE}/posts/1", timeout=10)
    for field in ("userId", "id", "title", "body"):
        assert field in response.json()


def test_get_missing_post_returns_404():
    response = requests.get(f"{BASE}/posts/9999", timeout=10)
    assert response.status_code == 404
