import { NavBar } from "@/components/NavBar";
import { Hero } from "@/components/Hero";
import { FeatureGrid } from "@/components/FeatureGrid";
import { ArchitectureShowcase } from "@/components/ArchitectureShowcase";
import { Footer } from "@/components/Footer";

export default function Page() {
  return (
    <main className="flex min-h-screen flex-col bg-[radial-gradient(circle_at_top,#1e293b,transparent_60%)] text-slate-100">
      <NavBar />
      <Hero />
      <FeatureGrid />
      <ArchitectureShowcase />
      <Footer />
    </main>
  );
}
