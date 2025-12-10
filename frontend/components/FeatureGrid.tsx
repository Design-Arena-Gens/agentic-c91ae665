import { BoltIcon, ChartBarIcon, ShieldCheckIcon, CpuChipIcon } from "@heroicons/react/24/outline";

const features = [
  {
    title: "Real-Time Streaming",
    description: "Spark Structured Streaming ingests telemetry at millisecond latency to keep forecasts fresh.",
    icon: BoltIcon
  },
  {
    title: "AI-Powered Accuracy",
    description: "Custom LSTM ensembles adapt to seasonal patterns and distribution grid anomalies automatically.",
    icon: ChartBarIcon
  },
  {
    title: "Blockchain Auditability",
    description: "Ethereum and Hyperledger notarize every forecast for tamper-proof compliance.",
    icon: ShieldCheckIcon
  },
  {
    title: "Edge-to-Cloud Pipeline",
    description: "Kafka, FastAPI, and WebSockets bridge OT and IT systems for unified energy intelligence.",
    icon: CpuChipIcon
  }
];

export function FeatureGrid() {
  return (
    <section id="features" className="mx-auto mt-24 w-full max-w-6xl py-12">
      <div className="mb-12 max-w-2xl">
        <h2 className="text-3xl font-semibold text-white">Purpose-built for decentralized energy networks.</h2>
        <p className="mt-4 text-base text-slate-300">
          Operationalize forecasting from generation to consumption with an integrated data, AI, and blockchain stack.
        </p>
      </div>
      <div className="grid gap-6 md:grid-cols-2">
        {features.map((feature) => (
          <div key={feature.title} className="rounded-2xl border border-slate-800 bg-slate-900/50 p-6">
            <feature.icon className="h-8 w-8 text-accent" />
            <h3 className="mt-4 text-xl font-semibold text-white">{feature.title}</h3>
            <p className="mt-2 text-sm text-slate-300">{feature.description}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
