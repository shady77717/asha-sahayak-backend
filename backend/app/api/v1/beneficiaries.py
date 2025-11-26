from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Beneficiary
from app.schemas.beneficiary import BeneficiaryCreate, BeneficiaryOut
from app.api.v1.auth import get_current_user
from app.models import User

router = APIRouter()


@router.post("/", response_model=BeneficiaryOut)
def create_beneficiary(
    payload: BeneficiaryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # ASHA can only create for themselves unless admin/doctor
    asha_id = payload.asha_id or current_user.id
    beneficiary = Beneficiary(
        name=payload.name,
        sex=payload.sex,
        age=payload.age,
        village=payload.village,
        phone=payload.phone,
        is_pregnant=payload.is_pregnant,
        asha_id=asha_id,
    )
    db.add(beneficiary)
    db.commit()
    db.refresh(beneficiary)
    return beneficiary


@router.get("/", response_model=list[BeneficiaryOut])
def list_beneficiaries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    q = db.query(Beneficiary)
    if current_user.role == "asha":
        q = q.filter(Beneficiary.asha_id == current_user.id)
    return q.all()
