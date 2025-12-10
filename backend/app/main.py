import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import forecasts, health
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.services.model_service import ensure_registry_ready

configure_logging()
logger = logging.getLogger(__name__)

settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    openapi_url=f"{settings.api_v1_str}/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event() -> None:
    await ensure_registry_ready()
    logger.info("Application startup complete")


app.include_router(health.router, prefix=settings.api_v1_str)
app.include_router(forecasts.router, prefix=settings.api_v1_str)
