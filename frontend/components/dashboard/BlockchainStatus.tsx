"use client";

import { useState } from "react";
import { CheckBadgeIcon, ArrowTopRightOnSquareIcon } from "@heroicons/react/24/outline";

type Props = {
  txHash?: string;
};

export function BlockchainStatus({ txHash }: Props) {
  const [expanded, setExpanded] = useState(false);
  const explorer = txHash ? `https://sepolia.etherscan.io/tx/${txHash}` : undefined;

  return (
    <div className="rounded-2xl border border-emerald-800 bg-emerald-900/40 p-6 text-emerald-200">
      <div className="flex items-center gap-3">
        <CheckBadgeIcon className="h-8 w-8" />
        <div>
          <p className="text-sm uppercase tracking-wide text-emerald-400">Blockchain Integrity</p>
          <p className="text-lg font-semibold text-white">
            {txHash ? "Forecast notarized on-chain" : "Awaiting notarization"}
          </p>
        </div>
      </div>
      <button
        onClick={() => setExpanded((prev) => !prev)}
        className="mt-4 text-sm font-medium text-emerald-300 hover:text-white"
      >
        {expanded ? "Hide details" : "View notarization details"}
      </button>
      {expanded && (
        <div className="mt-3 space-y-2 text-sm text-emerald-200">
          <p>Smart contract: ForecastRegistry</p>
          <p>Network: Ethereum Sepolia</p>
          {txHash ? (
            <a
              className="inline-flex items-center gap-2 text-emerald-200 underline"
              href={explorer}
              target="_blank"
              rel="noreferrer"
            >
              View on Etherscan <ArrowTopRightOnSquareIcon className="h-4 w-4" />
            </a>
          ) : (
            <p>Transaction pending confirmation.</p>
          )}
        </div>
      )}
    </div>
  );
}
