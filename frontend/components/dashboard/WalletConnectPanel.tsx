"use client";

import { useEffect, useState } from "react";
import { ethers } from "ethers";

export function WalletConnectPanel() {
  const [account, setAccount] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!(window as any).ethereum) {
      setError("MetaMask not detected");
    }
  }, []);

  async function connect() {
    try {
      const provider = new ethers.BrowserProvider((window as any).ethereum);
      const accounts = await provider.send("eth_requestAccounts", []);
      setAccount(accounts[0]);
      setError(null);
    } catch (err: any) {
      setError(err.message ?? "Failed to connect wallet");
    }
  }

  return (
    <div className="rounded-2xl border border-slate-800 bg-slate-900/50 p-6">
      <h3 className="text-lg font-semibold text-white">Wallet Verification</h3>
      <p className="mt-2 text-sm text-slate-400">
        Connect a wallet to verify forecast notarization on-chain with MetaMask.
      </p>
      <button
        onClick={connect}
        className="mt-4 rounded-full bg-accent px-4 py-2 text-sm font-semibold text-white shadow-md shadow-blue-500/30"
      >
        {account ? "Wallet Connected" : "Connect MetaMask"}
      </button>
      {account && <p className="mt-2 text-xs text-slate-400">Connected: {account}</p>}
      {error && <p className="mt-2 text-xs text-rose-400">{error}</p>}
    </div>
  );
}
