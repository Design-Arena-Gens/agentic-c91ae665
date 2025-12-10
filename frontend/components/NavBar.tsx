import Link from "next/link";
import { Bars3Icon } from "@heroicons/react/24/outline";
import { useState } from "react";
import clsx from "clsx";

const links = [
  { href: "#features", label: "Features" },
  { href: "#architecture", label: "Architecture" },
  { href: "/dashboard", label: "Dashboard" }
];

export function NavBar() {
  const [open, setOpen] = useState(false);
  return (
    <header className="mx-auto flex w-full max-w-6xl items-center justify-between px-4 py-6">
      <Link href="/" className="text-xl font-semibold tracking-tight text-white">
        Decentralized Energy Forecasting
      </Link>
      <nav className="hidden gap-6 md:flex">
        {links.map((link) => (
          <Link key={link.href} href={link.href} className="text-sm font-medium text-slate-200 hover:text-accent">
            {link.label}
          </Link>
        ))}
      </nav>
      <button
        className="rounded-md border border-slate-700 p-2 text-slate-200 md:hidden"
        onClick={() => setOpen((prev) => !prev)}
      >
        <Bars3Icon className="h-6 w-6" />
      </button>
      <div
        className={clsx(
          "absolute left-0 top-20 flex w-full flex-col gap-4 bg-slate-950 px-6 py-6 shadow-lg md:hidden",
          open ? "opacity-100" : "hidden"
        )}
      >
        {links.map((link) => (
          <Link
            key={link.href}
            href={link.href}
            className="text-sm font-medium text-slate-200 hover:text-accent"
            onClick={() => setOpen(false)}
          >
            {link.label}
          </Link>
        ))}
      </div>
    </header>
  );
}
