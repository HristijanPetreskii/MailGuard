
import re
from urllib.parse import urlparse


def analyze_email(sender: str, subject: str, body: str):
    findings = []

    text = f"{subject} {body}".lower()

    suspicious_words = [
        "urgent",
        "verify your account",
        "password",
        "bank account",
        "click here",
        "suspended account",
        "confirm your identity"
    ]

    for word in suspicious_words:
        if word in text:
            findings.append(
                f"Suspicious phrase detected: {word}"
            )

    urls = re.findall(r"https?://[^\s<>\"']+", body)

    for url in urls:
        parsed_url = urlparse(url)
        hostname = parsed_url.hostname

        if not hostname:
            findings.append("Invalid URL detected")
            continue

        if parsed_url.username or parsed_url.password:
            findings.append(
                "URL contains suspicious user information"
            )

        if parsed_url.scheme != "https":
            findings.append(
                "URL does not use HTTPS"
            )

        if len(hostname) > 50:
            findings.append(
                "URL contains an unusually long hostname"
            )

    if not re.match(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        sender
    ):
        findings.append("Invalid sender email address")

    if len(findings) >= 3:
        risk_level = "HIGH"
    elif len(findings) >= 1:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "is_suspicious": len(findings) > 0,
        "risk_level": risk_level,
        "findings": findings
    }
