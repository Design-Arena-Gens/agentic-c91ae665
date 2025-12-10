from datetime import datetime
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect
from motor.motor_asyncio import AsyncIOMotorDatabase
from starlette.websockets import WebSocketState

from app.dependencies import get_db
from app.schemas.forecast import ForecastHistoryQuery, ForecastRequest, ForecastResponse
from app.services.model_service import ForecastService

router = APIRouter()


@router.post("/forecasts", response_model=ForecastResponse)
async def create_forecast(
    payload: ForecastRequest,
    db: AsyncIOMotorDatabase = Depends(get_db),
) -> Any:
    service = ForecastService(db)
    feature_matrix = [[0.5] * 16]  # Placeholder for engineered features
    forecast = await service.predict(payload.asset_id, payload.horizon_minutes, feature_matrix)
    response = ForecastResponse(
        forecast_id=str(forecast["_id"]),
        asset_id=forecast["asset_id"],
        generated_at=forecast["generated_at"],
        horizon_minutes=forecast["horizon_minutes"],
        points=[
            {
                "timestamp": forecast["generated_at"],
                "predicted_load": forecast["predicted_load"],
                "confidence": forecast["confidence"],
            }
        ],
        blockchain_tx_hash=forecast.get("blockchain_tx_hash"),
    )
    return response


@router.get("/forecasts/latest", response_model=ForecastResponse)
async def get_latest_forecast(asset_id: str, db: AsyncIOMotorDatabase = Depends(get_db)) -> Any:
    service = ForecastService(db)
    forecast = await service.latest(asset_id)
    if not forecast:
        raise HTTPException(status_code=404, detail="Forecast not found")
    return ForecastResponse(
        forecast_id=str(forecast["_id"]),
        asset_id=forecast["asset_id"],
        generated_at=forecast["generated_at"],
        horizon_minutes=forecast["horizon_minutes"],
        points=[
            {
                "timestamp": forecast["generated_at"],
                "predicted_load": forecast["predicted_load"],
                "confidence": forecast["confidence"],
            }
        ],
        blockchain_tx_hash=forecast.get("blockchain_tx_hash"),
    )


@router.get("/forecasts/history")
async def get_forecast_history(
    asset_id: str,
    start: datetime,
    end: datetime,
    db: AsyncIOMotorDatabase = Depends(get_db),
) -> list[dict[str, Any]]:
    service = ForecastService(db)
    records = await service.history(asset_id, start, end)
    return [
        {
            "timestamp": record["generated_at"],
            "predicted_load": record["predicted_load"],
            "confidence": record["confidence"],
            "blockchain_tx_hash": record.get("blockchain_tx_hash"),
        }
        for record in records
    ]


@router.websocket("/ws/forecasts/live")
async def websocket_forecasts(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            if websocket.application_state == WebSocketState.DISCONNECTED:
                break
            await websocket.send_json({"event": "heartbeat", "timestamp": datetime.utcnow().isoformat()})
            await websocket.receive_text()
    except WebSocketDisconnect:
        return
