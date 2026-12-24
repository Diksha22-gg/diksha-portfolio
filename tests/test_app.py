import sqlite3

import pytest

from app import create_app

GOOD = {"name": "A", "email": "a@example.com", "message": "Hello"}


@pytest.fixture
def app(tmp_path):
    return create_app({"DATABASE": str(tmp_path / "t.db"), "TESTING": True})


@pytest.fixture
def client(app):
    client = app.test_client()
    client.get("/")
    return client


def send(client, **override):
    with client.session_transaction() as s:
        token = s["csrf"]
    return client.post("/api/contact", json={**GOOD, "csrf": token, **override})


def count(app):
    return sqlite3.connect(app.config["DATABASE"]).execute("SELECT COUNT(*) FROM messages").fetchone()[0]


def test_pages(client):
    assert client.get("/").status_code == 200
    assert client.get("/projects/cuproof-mcp-server").status_code == 200
    assert client.get("/projects/nope").status_code == 404
    assert "Content-Security-Policy" in client.get("/").headers


def test_message_saved_then_rate_limited(app, client):
    assert send(client).status_code == 200
    assert send(client).status_code == 429
    assert count(app) == 1


def test_bad_token_rejected(app, client):
    assert send(client, csrf="wrong").status_code == 403
    assert send(client, csrf="é").status_code == 403
    assert count(app) == 0


def test_validation(app, client):
    response = send(client, email="nope", message="")
    assert response.status_code == 400
    assert set(response.get_json()["fields"]) == {"email", "message"}
    assert count(app) == 0


def test_honeypot(app, client):
    assert send(client, website="spam").status_code == 200
    assert count(app) == 0
