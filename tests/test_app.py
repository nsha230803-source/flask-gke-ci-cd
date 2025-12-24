from app.main import app

def test_health():
    client = app.test_client()
    assert client.get("/").status_code == 200
