from datetime import datetime
from pydantic import BaseModel, Field


class TriageCaseBase(BaseModel):
    beneficiary_id: int
    asha_id: int
    modality: str = Field(description="cough | skin | manual")
    triage_level: str = Field(description="red | yellow | green")
    ai_model_version: str | None = None
    notes: str | None = None


class TriageCaseCreate(TriageCaseBase):
    pass


class TriageCaseOut(TriageCaseBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
