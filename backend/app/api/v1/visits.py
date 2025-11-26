from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Visit
from app.schemas.visit import VisitCreate, VisitOut
from app.api.v1.auth import get_current_user
from app.models import User

router = APIRouter()


@router.post("/", response_model=VisitOut)
def create_visit(
    payload: VisitCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role == "asha" and payload.asha_id != current_user.id:
        payload.asha_id = current_user.id

    visit = Visit(
        beneficiary_id=payload.beneficiary_id,
        asha_id=payload.asha_id,
        notes=payload.notes,
    )
    db.add(visit)
    db.commit()
    db.refresh(visit)
    return visit


@router.get("/", response_model=list[VisitOut])
def list_visits(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    q = db.query(Visit)
    if current_user.role == "asha":
        q = q.filter(Visit.asha_id == current_user.id)
    return q.all()
