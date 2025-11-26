from fastapi import FastAPI

from app.api.v1.routes_example import router as example_router

app = FastAPI(
    title="Asha Sahayak API",
    version="1.0.0",
    description="Backend for Asha Sahayak"
)

@app.get("/")
def root():
    return {"message": "Asha Sahayak backend is running ??"}

app.include_router(example_router, prefix="/api/v1", tags=["Example"])
