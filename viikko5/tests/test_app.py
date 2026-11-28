from app import create_app


def test_home_page():
    client = create_app().test_client()
    response = client.get("/viikko5/")

    assert response.status_code == 200
    assert b"Chat" in response.data


def test_health():
    client = create_app().test_client()
    response = client.get("/viikko5/health")

    assert response.status_code == 200
    assert response.json["commit"] == "local"

def test_chat_reply():
    client = create_app().test_client()
    response = client.post(
        "/viikko5/chat",
        json={"message": "Hei"},
    )

    assert response.status_code == 200
    assert response.json["reply"] == "Sain viestisi: Hei"
