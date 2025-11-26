from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import TriageCase
from app.schemas.triage_case import TriageCaseCreate, TriageCaseOut
from app.api.v1.auth import get_current_user
from app.models import User

router = APIRouter()


@router.post("/", response_model=TriageCaseOut)
def create_triage_case(
    payload: TriageCaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role == "asha":
        payload.asha_id = current_user.id

    case = TriageCase(
        beneficiary_id=payload.beneficiary_id,
        asha_id=payload.asha_id,
        modality=payload.modality,
        triage_level=payload.triage_level,
        ai_model_version=payload.ai_model_version,
        notes=payload.notes,
    )
    db.add(case)
    db.commit()
    db.refresh(case)
    return case


@router.get("/flagged", response_model=list[TriageCaseOut])
def list_flagged_cases(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # For PHC dashboard: show all RED cases
    q = db.query(TriageCase).filter(TriageCase.triage_level == "red")
    return q.order_by(TriageCase.created_at.desc()).all()
