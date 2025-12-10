export function Footer() {
  return (
    <footer className="mt-24 border-t border-slate-800 py-8">
      <div className="mx-auto flex w-full max-w-6xl flex-col gap-2 px-4 text-sm text-slate-400 md:flex-row md:items-center md:justify-between">
        <span>© {new Date().getFullYear()} Decentralized Energy Forecasting.</span>
        <span>Built with LSTM, Spark Streaming, FastAPI, and Ethereum.</span>
      </div>
    </footer>
  );
}
