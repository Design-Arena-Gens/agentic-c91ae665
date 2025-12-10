export function ArchitectureShowcase() {
  const items = [
    {
      label: "Streaming Mesh",
      details: "Kafka topics orchestrate IoT and weather telemetry for Spark."
    },
    {
      label: "Model Fabric",
      details: "FastAPI hosts LSTM inference with auto-scaling via Kubernetes."
    },
    {
      label: "Blockchain Ledger",
      details: "Forecast hashes notarized using ForecastRegistry smart contract."
    },
    {
      label: "Frontend Delivery",
      details: "Next.js on Vercel with Tailwind dashboards and wallet auth."
    }
  ];

  return (
    <section id="architecture" className="mx-auto mt-24 w-full max-w-6xl rounded-3xl border border-slate-800 bg-slate-900/40 p-10">
      <h2 className="text-3xl font-semibold text-white">Comprehensive system architecture.</h2>
      <p className="mt-4 text-base text-slate-300">
        Modular microservices, audited smart contracts, and event-driven AI ensure resilience at scale.
      </p>
      <div className="mt-8 grid gap-4 md:grid-cols-2">
        {items.map((item) => (
          <div key={item.label} className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
            <h3 className="text-lg font-semibold text-white">{item.label}</h3>
            <p className="mt-2 text-sm text-slate-300">{item.details}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
