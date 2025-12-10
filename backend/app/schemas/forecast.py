from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class ForecastPoint(BaseModel):
    timestamp: datetime
    predicted_load: float = Field(..., description="Predicted energy load (kWh)")
    confidence: float = Field(..., ge=0.0, le=1.0)


class ForecastResponse(BaseModel):
    forecast_id: str
    asset_id: str
    generated_at: datetime
    horizon_minutes: int
    points: List[ForecastPoint]
    blockchain_tx_hash: Optional[str]


class ForecastRequest(BaseModel):
    asset_id: str
    horizon_minutes: int = Field(60, ge=15, le=1440)


class ForecastHistoryQuery(BaseModel):
    asset_id: str
    start: datetime
    end: datetime
