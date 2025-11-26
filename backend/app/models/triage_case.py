from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from app.db import Base


class TriageCase(Base):
    __tablename__ = "triage_cases"

    id = Column(Integer, primary_key=True, index=True)
    beneficiary_id = Column(Integer, ForeignKey("beneficiaries.id"))
    asha_id = Column(Integer, ForeignKey("users.id"))

    modality = Column(String, nullable=False)  # "cough", "skin", "manual"
    triage_level = Column(String, nullable=False)  # "red", "yellow", "green"
    ai_model_version = Column(String, nullable=True)
    notes = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    beneficiary = relationship("Beneficiary")
    asha = relationship("User")
