from datetime import datetime

import pytest
from fastapi.testclient import TestClient

import app.routers.analytics as analytics
from app.main import app


client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_swagger_documentation_is_available() -> None:
    response = client.get("/docs")

    assert response.status_code == 200


@pytest.mark.parametrize(
    "endpoint",
    [
        "/api/v1/analytics/artists",
        "/api/v1/analytics/playlists",
        "/api/v1/analytics/genres",
    ],
)
def test_limit_above_100_is_rejected(endpoint: str) -> None:
    response = client.get(endpoint, params={"limit": 101})

    assert response.status_code == 422


def test_freshness_returns_expected_response(monkeypatch) -> None:
    def fake_fetch_all(query: str, parameters=()):
        return [
            {
                "DatasetName": "ListeningEvent",
                "LatestRecordAt": datetime(2026, 8, 3, 6, 7, 37),
                "RecordCount": 3000,
            }
        ]

    monkeypatch.setattr(analytics, "fetch_all", fake_fetch_all)

    response = client.get("/api/v1/analytics/freshness")

    assert response.status_code == 200
    assert response.json()[0]["dataset_name"] == "ListeningEvent"
    assert response.json()[0]["record_count"] == 3000