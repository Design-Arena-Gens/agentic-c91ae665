import json
import logging

from celery import Celery

from app.core.config import get_settings
from app.services.blockchain_service import BlockchainService

logger = logging.getLogger(__name__)
settings = get_settings()

celery_app = Celery(
    "notary",
    broker=settings.celery_broker_url,
    backend=settings.celery_backend_url,
)


@celery_app.task(name="notarize_forecast")
def notarize_forecast(payload: dict) -> str | None:
    service = BlockchainService()
    tx_hash = service.notarize_sync(payload)
    if tx_hash:
        logger.info("Forecast notarized: %s", tx_hash)
    return tx_hash
