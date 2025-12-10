export type ForecastPoint = {
  timestamp: string;
  predicted_load: number;
  confidence: number;
  blockchain_tx_hash?: string;
};

export type ForecastResponse = {
  forecast_id: string;
  asset_id: string;
  generated_at: string;
  horizon_minutes: number;
  points: ForecastPoint[];
  blockchain_tx_hash?: string;
};
