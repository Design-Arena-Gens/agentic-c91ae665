from functools import lru_cache
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    app_name: str = "Decentralized Energy Forecasting"
    api_v1_str: str = "/api/v1"
    mongo_dsn: str = Field("mongodb://localhost:27017/energy", env="MONGO_DSN")
    kafka_bootstrap_servers: str = Field("localhost:9092", env="KAFKA_BOOTSTRAP_SERVERS")
    inference_topic: str = Field("model.inference", env="MODEL_INFERENCE_TOPIC")
    forecast_collection: str = Field("forecasts", env="FORECAST_COLLECTION")
    feature_collection: str = Field("features", env="FEATURE_COLLECTION")
    websocket_channel: str = Field("forecasts.live", env="WEBSOCKET_CHANNEL")
    blockchain_rpc_url: str = Field("https://rpc.sepolia.org", env="BLOCKCHAIN_RPC_URL")
    blockchain_private_key: str = Field("0x" + "0" * 64, env="BLOCKCHAIN_PRIVATE_KEY")
    blockchain_contract_address: str = Field("0x" + "0" * 40, env="BLOCKCHAIN_CONTRACT_ADDRESS")
    redis_url: str = Field("redis://localhost:6379/0", env="REDIS_URL")
    celery_broker_url: str = Field("redis://localhost:6379/1", env="CELERY_BROKER_URL")
    celery_backend_url: str = Field("redis://localhost:6379/2", env="CELERY_BACKEND_URL")
    model_path: str = Field("models/lstm_energy.pt", env="MODEL_PATH")
    scaler_path: str = Field("models/scaler.pkl", env="SCALER_PATH")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
