type OverviewCardProps = {
  title: string;
  value: string;
  trend: string;
};

const cards: OverviewCardProps[] = [
  { title: "Current Load Forecast", value: "52.4 MW", trend: "+2.3% vs baseline" },
  { title: "Confidence Level", value: "91%", trend: "±4.2% interval" },
  { title: "Active Assets", value: "128", trend: "12 on watchlist" }
];

export function OverviewCards() {
  return (
    <div className="grid gap-4 sm:grid-cols-3">
      {cards.map((card) => (
        <div key={card.title} className="rounded-2xl border border-slate-800 bg-slate-900/50 p-6 shadow-lg shadow-black/30">
          <p className="text-sm text-slate-400">{card.title}</p>
          <p className="mt-3 text-2xl font-semibold text-white">{card.value}</p>
          <p className="mt-2 text-sm text-slate-500">{card.trend}</p>
        </div>
      ))}
    </div>
  );
}
