
from app.services.email_analyzer import analyze_email


def test_suspicious_email():
    result = analyze_email(
        sender="unknown@example.com",
        subject="URGENT: Verify your account",
        body="Click here to confirm your identity."
    )

    assert result["is_suspicious"] is True
    assert result["risk_level"] == "HIGH"
    assert len(result["findings"]) >= 3


def test_safe_email():
    result = analyze_email(
        sender="friend@example.com",
        subject="Meeting tomorrow",
        body="Hello, let's meet tomorrow at 10."
    )

    assert result["is_suspicious"] is False
    assert result["risk_level"] == "LOW"
    assert len(result["findings"]) == 0


def test_invalid_sender():
    result = analyze_email(
        sender="invalid-email",
        subject="Hello",
        body="Normal message."
    )

    assert result["is_suspicious"] is True
    assert "Invalid sender email address" in result["findings"]


def test_http_url():
    result = analyze_email(
        sender="user@example.com",
        subject="Hello",
        body="Visit http://example.com"
    )

    assert "URL does not use HTTPS" in result["findings"]
