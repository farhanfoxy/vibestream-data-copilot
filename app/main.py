from fastapi import FastAPI

from app.routers.analytics import router as analytics_router


app = FastAPI(
    title="VibeStream Data Copilot API",
    description="Secure read-only analytics API for VibeStream.",
    version="0.1.0",
)

app.include_router(analytics_router)


@app.get("/", tags=["System"])
def root() -> dict[str, str]:
    return {
        "service": "VibeStream Data Copilot API",
        "documentation": "/docs",
    }


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "vibestream-data-copilot-api",
    }