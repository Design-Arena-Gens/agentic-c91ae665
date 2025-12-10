import Link from "next/link";

export function Hero() {
  return (
    <section className="relative mx-auto mt-16 flex w-full max-w-6xl flex-col items-start gap-8 rounded-3xl bg-slate-900/60 p-12 backdrop-blur-lg">
      <div className="flex flex-col gap-4">
        <span className="w-fit rounded-full border border-accent/40 bg-accent/10 px-4 py-1 text-xs font-semibold uppercase text-accent">
          Blockchain-Verified Forecasting
        </span>
        <h1 className="text-4xl font-bold leading-tight text-white md:text-6xl">
          Predict energy demand in real-time with decentralized verifiability.
        </h1>
        <p className="max-w-2xl text-lg text-slate-300">
          Leverage LSTM models, Spark streaming, and Ethereum notarization to deliver auditable energy insights across
          your distributed grid assets.
        </p>
      </div>
      <div className="flex flex-col items-center gap-4 sm:flex-row">
        <Link
          href="/dashboard"
          className="rounded-full bg-accent px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-blue-500/40"
        >
          Launch Analytics Dashboard
        </Link>
        <Link href="#architecture" className="text-sm font-semibold text-slate-300 hover:text-white">
          View Architecture →
        </Link>
      </div>
    </section>
  );
}
