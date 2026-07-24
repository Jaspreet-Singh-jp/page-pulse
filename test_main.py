import pytest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from main import app
from scraper import analyze_url

client = TestClient(app)

# 1. Happy Path Test: Valid HTML Webpage Audit
def test_audit_endpoint_success():
    response = client.post("/api/audit", json={"url": "https://example.com"})
    assert response.status_code == 200
    data = response.json()
    assert data["status_code"] == 200
    assert "Example Domain" in data["title"]
    assert data["h1_count"] == 1
    assert data["word_count"] > 0

# 2. Failure Case 1: Invalid / Unreachable Domain
def test_audit_endpoint_invalid_domain():
    response = client.post("/api/audit", json={"url": "https://this-domain-does-not-exist-99999.com"})
    assert response.status_code == 400
    data = response.json()
    assert "Could not connect to the server" in data["detail"]

# 3. Failure Case 2: Non-HTML Content Direct Request (Mocked)
@patch("scraper.requests.get")
def test_scraper_non_html_failure(mock_get):
    # Simulate a network response returning a raw PNG header
    mock_response = MagicMock()
    mock_response.headers = {"Content-Type": "image/png"}
    mock_get.return_value = mock_response

    with pytest.raises(ValueError) as exc_info:
        analyze_url("https://example.com/logo.png")
    
    assert "Invalid content type 'image/png'" in str(exc_info.value)