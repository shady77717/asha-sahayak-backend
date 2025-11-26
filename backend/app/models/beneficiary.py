from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.db import Base


class Beneficiary(Base):
    __tablename__ = "beneficiaries"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    sex = Column(String, nullable=True)
    age = Column(Integer, nullable=True)
    village = Column(String, nullable=True)
    phone = Column(String, nullable=True)

    asha_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    asha = relationship("User")

    is_pregnant = Column(Boolean, default=False)
    high_risk_flag = Column(Boolean, default=False)
