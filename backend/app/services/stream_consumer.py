import asyncio
import json
import logging
from typing import Any, Dict

from aiokafka import AIOKafkaConsumer

from app.core.config import get_settings
from app.db.mongo import get_database
from app.services.model_service import ForecastService
from app.services.blockchain_service import BlockchainService

logger = logging.getLogger(__name__)


class InferenceConsumer:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.consumer = AIOKafkaConsumer(
            self.settings.inference_topic,
            bootstrap_servers=self.settings.kafka_bootstrap_servers,
            value_deserializer=lambda msg: json.loads(msg.decode("utf-8")),
            enable_auto_commit=True,
        )
        self.blockchain = BlockchainService()

    async def start(self) -> None:
        await self.consumer.start()
        try:
            await self._consume()
        finally:
            await self.consumer.stop()

    async def _consume(self) -> None:
        db = get_database()
        service = ForecastService(db)
        async for message in self.consumer:
            await self._handle_message(service, message.value)

    async def _handle_message(self, service: ForecastService, payload: Dict[str, Any]) -> None:
        asset_id = payload.get("asset_id", "unknown")
        features = payload.get("features", [[0.0] * 16])
        horizon = payload.get("horizon_minutes", 60)
        forecast = await service.predict(asset_id, horizon, [features])
        tx_hash = await self.blockchain.notarize(
            {
                "asset_id": asset_id,
                "forecast_id": str(forecast["_id"]),
                "predicted_load": forecast["predicted_load"],
                "timestamp": forecast["generated_at"].isoformat(),
                "metadata": payload.get("metadata", ""),
            }
        )
        if tx_hash:
            await service.db[self.settings.forecast_collection].update_one(
                {"_id": forecast["_id"]}, {"$set": {"blockchain_tx_hash": tx_hash}}
            )
            logger.info("Forecast %s notarized: %s", forecast["_id"], tx_hash)


async def run_consumer() -> None:
    consumer = InferenceConsumer()
    await consumer.start()


if __name__ == "__main__":
    asyncio.run(run_consumer())
