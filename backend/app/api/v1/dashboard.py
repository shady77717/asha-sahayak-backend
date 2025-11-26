from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import TriageCase, Beneficiary, Visit

router = APIRouter()


@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    total_beneficiaries = db.query(Beneficiary).count()
    total_visits = db.query(Visit).count()
    red_cases = db.query(TriageCase).filter(TriageCase.triage_level == "red").count()
    yellow_cases = db.query(TriageCase).filter(TriageCase.triage_level == "yellow").count()
    green_cases = db.query(TriageCase).filter(TriageCase.triage_level == "green").count()

    return {
        "beneficiaries": total_beneficiaries,
        "visits": total_visits,
        "triage": {
            "red": red_cases,
            "yellow": yellow_cases,
            "green": green_cases,
        },
    }
