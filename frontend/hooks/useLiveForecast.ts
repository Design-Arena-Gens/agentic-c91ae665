import { useEffect, useRef, useState } from "react";
import { ForecastPoint } from "@/types/forecast";

const WS_URL = process.env.NEXT_PUBLIC_WS_URL ?? "ws://localhost:8000/api/v1/ws/forecasts/live";

export function useLiveForecast(assetId: string) {
  const [points, setPoints] = useState<ForecastPoint[]>([]);
  const socketRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    const url = new URL(WS_URL);
    url.searchParams.append("asset_id", assetId);
    const ws = new WebSocket(url.toString());
    socketRef.current = ws;

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.predicted_load) {
          setPoints((prev) => [...prev.slice(-99), data as ForecastPoint]);
        }
      } catch (err) {
        console.error("Invalid WebSocket payload", err);
      }
    };

    return () => {
      ws.close();
    };
  }, [assetId]);

  return { points };
}
