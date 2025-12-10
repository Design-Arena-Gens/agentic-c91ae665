"use client";

import { NavBar } from "@/components/NavBar";
import { Footer } from "@/components/Footer";
import { OverviewCards } from "@/components/dashboard/OverviewCards";
import { ForecastChart } from "@/components/dashboard/ForecastChart";
import { LiveFeed } from "@/components/dashboard/LiveFeed";
import { WalletConnectPanel } from "@/components/dashboard/WalletConnectPanel";
import { BlockchainStatus } from "@/components/dashboard/BlockchainStatus";
import { useEffect, useState } from "react";
import { ForecastPoint } from "@/types/forecast";
import { fetchLatestForecast } from "@/lib/api";

const ASSET_ID = "microgrid-001";

export default function DashboardPage() {
  const [latestPoints, setLatestPoints] = useState<ForecastPoint[]>([]);
  const [txHash, setTxHash] = useState<string | undefined>();

  useEffect(() => {
    async function loadLatest() {
      try {
        const forecast = await fetchLatestForecast(ASSET_ID);
        setLatestPoints(forecast.points);
        setTxHash(forecast.blockchain_tx_hash);
      } catch (err) {
        console.error(err);
      }
    }
    loadLatest();
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100">
      <NavBar />
      <section className="mx-auto w-full max-w-6xl px-4 py-12">
        <div className="flex flex-col gap-8">
          <header>
            <p className="text-sm uppercase tracking-widest text-slate-500">Operations Center</p>
            <h1 className="mt-2 text-3xl font-semibold text-white">Analytics Dashboard</h1>
            <p className="mt-2 text-sm text-slate-400">
              Monitoring asset {ASSET_ID}. Data synchronized with blockchain notarization.
            </p>
          </header>
          <OverviewCards />
          <div className="grid gap-6 lg:grid-cols-3">
            <div className="space-y-6 lg:col-span-2">
              <ForecastChart data={latestPoints} />
              <LiveFeed assetId={ASSET_ID} />
            </div>
            <div className="space-y-6">
              <WalletConnectPanel />
              <BlockchainStatus txHash={txHash} />
            </div>
          </div>
        </div>
      </section>
      <Footer />
    </main>
  );
}
