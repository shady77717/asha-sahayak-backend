from fastapi import FastAPI

from app.db import Base, engine
from app.api.v1.auth import router as auth_router
from app.api.v1.beneficiaries import router as beneficiaries_router
from app.api.v1.visits import router as visits_router
from app.api.v1.triage import router as triage_router
from app.api.v1.dashboard import router as dashboard_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ASHA Sahayak API",
    version="1.0.0",
    description="Backend for ASHA Sahayak – AI assistant for rural health workers.",
)


@app.get("/")
def root():
    return {"message": "ASHA Sahayak backend running ??"}


app.include_router(auth_router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(beneficiaries_router, prefix="/api/v1/beneficiaries", tags=["Beneficiaries"])
app.include_router(visits_router, prefix="/api/v1/visits", tags=["Visits"])
app.include_router(triage_router, prefix="/api/v1/triage", tags=["Triage"])
app.include_router(dashboard_router, prefix="/api/v1/dashboard", tags=["Dashboard"])
