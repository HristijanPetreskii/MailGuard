
# MailGuard – Email Security Analyzer

MailGuard is a Python-based email security analysis API built with FastAPI.

The application analyzes email messages and identifies potentially suspicious content using rule-based detection techniques.

## Features

- Email content analysis
- Detection of suspicious phrases
- Basic URL security checks
- Sender email format validation
- Risk classification (LOW, MEDIUM, HIGH)
- SQLite database integration
- Store and retrieve email analysis history
- REST API endpoints
- Automated unit and integration tests

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX

## Project Structure

```text
MailGuard/
├── app/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── main.py
│   └── database.py
├── tests/
│   ├── test_email_analyzer.py
│   └── test_api.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MailGuard
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API welcome message |
| GET | /health | Health check |
| POST | /api/analyze | Analyze an email |
| GET | /api/analyses | Retrieve all analyses |
| GET | /api/analyses/{analysis_id} | Retrieve a specific analysis |

## Example Request

```json
{
  "sender": "unknown@example.com",
  "subject": "URGENT: Verify your account",
  "body": "Click here to confirm your identity."
}
```

## Run Tests

```bash
python -m pytest -v
```

The project includes unit tests for the email analyzer and integration tests for the API endpoints.

## Disclaimer

MailGuard is an educational portfolio project demonstrating basic rule-based email security analysis.

It is not a production-grade phishing or malware detection system. Its findings should not be treated as definitive security assessments.
