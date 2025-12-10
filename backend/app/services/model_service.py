import asyncio
from datetime import datetime
from typing import Any, Dict, List

import numpy as np
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.config import get_settings
from app.models.lstm_model import ModelRegistry


class ForecastService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.settings = get_settings()

    async def ingest_feature_batch(self, batch: Dict[str, Any]) -> None:
        await self.db[self.settings.feature_collection].insert_one(batch)

    async def predict(
        self,
        asset_id: str,
        horizon_minutes: int,
        feature_matrix: List[List[float]],
        confidence: float = 0.9,
    ) -> Dict[str, Any]:
        registry = ModelRegistry.get_instance()
        features = np.array(feature_matrix, dtype=np.float32)
        prediction = await registry.predict(features)
        now = datetime.utcnow()
        forecast_doc = {
            "asset_id": asset_id,
            "generated_at": now,
            "horizon_minutes": horizon_minutes,
            "predicted_load": prediction,
            "confidence": confidence,
        }
        result = await self.db[self.settings.forecast_collection].insert_one(forecast_doc)
        forecast_doc["_id"] = result.inserted_id
        return forecast_doc

    async def latest(self, asset_id: str) -> Dict[str, Any] | None:
        return await self.db[self.settings.forecast_collection].find_one(
            {"asset_id": asset_id}, sort=[("generated_at", -1)]
        )

    async def history(self, asset_id: str, start: datetime, end: datetime) -> List[Dict[str, Any]]:
        cursor = self.db[self.settings.forecast_collection].find(
            {"asset_id": asset_id, "generated_at": {"$gte": start, "$lte": end}}
        )
        return await cursor.to_list(length=1000)


async def bootstrap_model_registry() -> None:
    settings = get_settings()
    ModelRegistry.configure(settings.model_path, settings.scaler_path)
    await ModelRegistry.get_instance().load()


async def ensure_registry_ready() -> None:
    await bootstrap_model_registry()
    await asyncio.sleep(0)
