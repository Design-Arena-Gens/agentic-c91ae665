from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Optional

import torch
from torch import nn
import numpy as np
import joblib


class EnergyLSTM(nn.Module):
    def __init__(self, input_size: int = 16, hidden_size: int = 64, num_layers: int = 2, output_size: int = 1):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
            dropout=0.2,
        )
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        output, _ = self.lstm(x)
        output = self.fc(output[:, -1, :])
        return output


class ModelRegistry:
    _instance: Optional["ModelRegistry"] = None

    def __init__(self, model_path: Path, scaler_path: Path):
        self.model_path = model_path
        self.scaler_path = scaler_path
        self.model: Optional[EnergyLSTM] = None
        self.scaler = None
        self.lock = asyncio.Lock()

    @classmethod
    def configure(cls, model_path: str, scaler_path: str) -> None:
        cls._instance = ModelRegistry(Path(model_path), Path(scaler_path))

    @classmethod
    def get_instance(cls) -> "ModelRegistry":
        if cls._instance is None:
            raise RuntimeError("ModelRegistry is not configured")
        return cls._instance

    async def load(self) -> None:
        async with self.lock:
            if self.model is not None and self.scaler is not None:
                return
            self.model = EnergyLSTM()
            if self.model_path.exists():
                self.model.load_state_dict(torch.load(self.model_path, map_location=torch.device("cpu")))
            else:
                # Initialize random weights for first run
                torch.save(self.model.state_dict(), self.model_path)
            self.model.eval()
            if self.scaler_path.exists():
                self.scaler = joblib.load(self.scaler_path)
            else:
                from sklearn.preprocessing import StandardScaler

                self.scaler = StandardScaler()
                joblib.dump(self.scaler, self.scaler_path)

    async def predict(self, features: np.ndarray) -> float:
        await self.load()
        assert self.model is not None
        assert self.scaler is not None
        scaled = self.scaler.transform(features)
        tensor = torch.tensor(scaled, dtype=torch.float32)
        with torch.no_grad():
            prediction = self.model(tensor)
        return float(prediction.numpy().reshape(-1)[0])
