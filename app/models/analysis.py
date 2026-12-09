
from sqlalchemy import Column, Integer, String, Boolean, JSON, DateTime
from datetime import datetime, timezone

from app.database import Base


class EmailAnalysis(Base):
    __tablename__ = "email_analyses"

    id = Column(Integer, primary_key=True, index=True)
    sender = Column(String, nullable=False)
    subject = Column(String, nullable=False)
    body = Column(String, nullable=False)

    is_suspicious = Column(Boolean, nullable=False)
    risk_level = Column(String, nullable=False)
    findings = Column(JSON, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
