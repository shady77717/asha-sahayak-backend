from datetime import datetime
from pydantic import BaseModel


class VisitBase(BaseModel):
    beneficiary_id: int
    notes: str | None = None


class VisitCreate(VisitBase):
    asha_id: int


class VisitOut(VisitBase):
    id: int
    asha_id: int
    created_at: datetime

    class Config:
        from_attributes = True
