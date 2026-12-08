from app.main import add, app


def test_add():
    assert add(2, 3) == 5


def test_home():
    response = app.test_client().get("/api/message")
    assert response.status_code == 200
    assert "Hello" in response.get_json()["message"]


def test_health():
    response = app.test_client().get("/health")
    assert response.get_json() == {"status": "ok"}


def test_ui_page():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"GitHub Actions" in response.data


def test_api_add():
    client = app.test_client()
    assert client.get("/api/add?a=2&b=3").get_json() == {"result": 5}
    assert client.get("/api/add?a=x&b=3").status_code == 400
