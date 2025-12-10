from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.config import Settings, get_settings
from app.db.mongo import get_database


async def get_db() -> AsyncIOMotorDatabase:
    return get_database()


def get_app_settings() -> Settings:
    return get_settings()
