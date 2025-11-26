from pydantic import BaseModel


class BeneficiaryBase(BaseModel):
    name: str
    sex: str | None = None
    age: int | None = None
    village: str | None = None
    phone: str | None = None
    is_pregnant: bool = False


class BeneficiaryCreate(BeneficiaryBase):
    asha_id: int | None = None


class BeneficiaryOut(BeneficiaryBase):
    id: int
    asha_id: int | None = None
    high_risk_flag: bool = False

    class Config:
        from_attributes = True
