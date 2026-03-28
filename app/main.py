from fastapi import FastAPI
from app.api.router import router as api_router

app = FastAPI(
    title="Freelancer AI Autopilot",
    version="0.1.0"
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/health")
def healthcheck() -> dict:
    return {"status": "ok"}