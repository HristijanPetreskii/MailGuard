
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


def test_analyze_email_endpoint(client):
    response = client.post(
        "/api/analyze",
        json={
            "sender": "unknown@example.com",
            "subject": "URGENT: Verify your account",
            "body": "Click here to confirm your identity."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["is_suspicious"] is True
    assert data["risk_level"] == "HIGH"


def test_get_all_analyses(client):
    client.post(
        "/api/analyze",
        json={
            "sender": "friend@example.com",
            "subject": "Meeting tomorrow",
            "body": "Hello, let's meet tomorrow."
        }
    )

    response = client.get("/api/analyses")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["sender"] == "friend@example.com"


def test_get_single_analysis(client):
    client.post(
        "/api/analyze",
        json={
            "sender": "user@example.com",
            "subject": "Test email",
            "body": "This is a test message."
        }
    )

    response = client.get("/api/analyses/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["subject"] == "Test email"
