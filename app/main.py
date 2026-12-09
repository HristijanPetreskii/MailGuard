from app.schemas.email import EmailRequest
from app.services.email_analyzer import analyze_email

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models.analysis import EmailAnalysis

from fastapi import FastAPI


app = FastAPI(
    title="MailGuard API",
    description="Email Security Analyzer",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {
        "message": "Welcome to MailGuard API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/api/analyze")
def analyze_email_endpoint(
    email: EmailRequest,
    db: Session = Depends(get_db)
):
    result = analyze_email(
        sender=email.sender,
        subject=email.subject,
        body=email.body
    )

    analysis = EmailAnalysis(
        sender=email.sender,
        subject=email.subject,
        body=email.body,
        is_suspicious=result["is_suspicious"],
        risk_level=result["risk_level"],
        findings=result["findings"]
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return {
        "id": analysis.id,
        "sender": analysis.sender,
        "is_suspicious": analysis.is_suspicious,
        "risk_level": analysis.risk_level,
        "findings": analysis.findings,
        "created_at": analysis.created_at
    }


@app.get("/api/analyses")
def get_analyses(db: Session = Depends(get_db)):
    analyses = db.query(EmailAnalysis).order_by(
        EmailAnalysis.created_at.desc()
    ).all()

    return analyses

@app.get("/api/analyses/{analysis_id}")
def get_analysis(
    analysis_id: int,
    db: Session = Depends(get_db)
):
    analysis = db.query(EmailAnalysis).filter(
        EmailAnalysis.id == analysis_id
    ).first()

    if analysis is None:
        return {"error": "Analysis not found"}

    return analysis