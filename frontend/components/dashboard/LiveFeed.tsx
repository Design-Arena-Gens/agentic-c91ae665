"use client";

import { useEffect, useState } from "react";
import { ForecastPoint } from "@/types/forecast";
import { useLiveForecast } from "@/hooks/useLiveForecast";

type Props = {
  assetId: string;
};

export function LiveFeed({ assetId }: Props) {
  const { points } = useLiveForecast(assetId);
  const [history, setHistory] = useState<ForecastPoint[]>([]);

  useEffect(() => {
    setHistory(points);
  }, [points]);

  return (
    <div className="rounded-2xl border border-slate-800 bg-slate-900/50 p-6">
      <h3 className="text-lg font-semibold text-white">Live Forecast Feed</h3>
      <div className="mt-4 max-h-64 overflow-y-auto text-sm">
        <table className="w-full table-fixed border-collapse">
          <thead>
            <tr className="text-left text-xs uppercase tracking-wider text-slate-400">
              <th className="pb-3">Timestamp</th>
              <th className="pb-3">Load (MW)</th>
              <th className="pb-3">Confidence</th>
            </tr>
          </thead>
          <tbody>
            {history.slice().reverse().map((item) => (
              <tr key={item.timestamp} className="border-t border-slate-800/50">
                <td className="py-3 text-slate-300">{new Date(item.timestamp).toLocaleTimeString()}</td>
                <td className="py-3 text-slate-100">{item.predicted_load.toFixed(2)}</td>
                <td className="py-3 text-slate-400">{(item.confidence * 100).toFixed(1)}%</td>
              </tr>
            ))}
            {history.length === 0 && (
              <tr>
                <td colSpan={3} className="py-6 text-center text-slate-500">
                  Awaiting live updates...
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
