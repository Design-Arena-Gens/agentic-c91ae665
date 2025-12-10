"use client";

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Tooltip,
  Legend
} from "chart.js";
import { Line } from "react-chartjs-2";
import { ForecastPoint } from "@/types/forecast";

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend);

type ForecastChartProps = {
  data: ForecastPoint[];
};

export function ForecastChart({ data }: ForecastChartProps) {
  const labels = data.map((point) => new Date(point.timestamp).toLocaleTimeString());
  const dataset = data.map((point) => point.predicted_load);

  return (
    <div className="rounded-2xl border border-slate-800 bg-slate-900/50 p-6">
      <h3 className="text-lg font-semibold text-white">Live Forecast vs Time</h3>
      <Line
        data={{
          labels,
          datasets: [
            {
              label: "Predicted Load (MW)",
              data: dataset,
              borderColor: "#3b82f6",
              backgroundColor: "rgba(59, 130, 246, 0.3)",
              tension: 0.4,
              fill: true
            }
          ]
        }}
        options={{
          responsive: true,
          plugins: {
            legend: {
              display: true,
              labels: { color: "#cbd5f5" }
            }
          },
          scales: {
            x: {
              ticks: { color: "#94a3b8" },
              grid: { color: "rgba(148, 163, 184, 0.1)" }
            },
            y: {
              ticks: { color: "#94a3b8" },
              grid: { color: "rgba(148, 163, 184, 0.1)" }
            }
          }
        }}
      />
    </div>
  );
}
