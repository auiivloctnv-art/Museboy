// Token Launch Radar — regenerates board.json from a saved DefiLlama snapshot.
//
// Usage (Node.js 22.18+; TypeScript runs as-is):
//   node main.ts
//
// Input:  data/protocols-snapshot.json  (snapshot of https://api.llama.fi/protocols)
// Output: board.json                    (ranked watchlist, >= 100 rows)
//
// Method
// ------
// A protocol counts as "no token recorded" when DefiLlama lists symbol as
// null/'-' AND has no gecko_id for it. Wrapped/staked/pegged products and
// custody/infra categories whose TVL is not farmable toward a launch
// (CEX, Liquid Staking/Restaking, Staking Pool, Bridge, Canonical Bridge,
// Restaked BTC, Chain, Payments) are excluded, as are names matching
// wrapped|staked|staking|pegged|bitcoin.
//
// Implied launch value = TVL x category FDV/TVL multiple (base case).
// Multiples are deliberately conservative vs. traded peers; low = 0.5x base,
// high = 2x base. This is a ranking heuristic, not a valuation promise.

import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

interface Protocol {
  name: string;
  symbol: string | null;
  gecko_id: string | null;
  category: string;
  chains: string[];
  tvl: number | null;
  url: string | null;
  twitter: string | null;
  description: string | null;
  change_7d: number | null;
}

const root = dirname(fileURLToPath(import.meta.url));
const snapshot: Protocol[] = JSON.parse(
  readFileSync(join(root, "data", "protocols-snapshot.json"), "utf8"),
);

const EXCLUDED_CATEGORIES = new Set([
  "CEX",
  "Liquid Staking",
  "Liquid Restaking",
  "Staking Pool",
  "Bridge",
  "Canonical Bridge",
  "Restaked BTC",
  "Restaking",
  "Chain",
  "Payments",
]);
const EXCLUDED_NAME = /wrapped|staked|staking|pegged|bitcoin/i;

// Base-case FDV/TVL multiple by category.
const MULTIPLES: Record<string, number> = {
  "Prediction Market": 2.0,
  Derivatives: 1.0,
  Dexs: 0.8,
  RWA: 0.6,
  Lending: 0.5,
  "Uncollateralized Lending": 0.5,
  CDP: 0.4,
  "CDP Manager": 0.4,
  Yield: 0.4,
  "Yield Aggregator": 0.4,
  "Basis Trading": 0.4,
  "Onchain Capital Allocator": 0.35,
  "Collateral Markets": 0.35,
  "Risk Curators": 0.25,
};
const DEFAULT_MULTIPLE = 0.4;

const FARM_PLANS: Record<string, string[]> = {
  Dexs: [
    "Provide liquidity in the deepest pools and keep it there across snapshots",
    "Route regular swap volume through the DEX instead of aggregators",
    "Use limit orders / advanced order types if offered",
  ],
  Lending: [
    "Supply a core asset and maintain an active borrow position",
    "Keep utilization healthy: avoid dust positions, top up periodically",
    "Use isolated/e-mode markets if the protocol is pushing them",
  ],
  Derivatives: [
    "Trade perps with real size and hold open interest across weeks",
    "Provide liquidity to the market-maker vault if one exists",
    "Avoid wash patterns: vary size, direction and holding time",
  ],
  "Prediction Market": [
    "Trade multiple markets with genuine directional views",
    "Provide liquidity on both sides of active markets",
    "Stay active across event cycles, not just headline events",
  ],
  "Risk Curators": [
    "Deposit into the curator's vaults on the underlying lending markets",
    "Spread across two or more of the curator's vaults/chains",
    "Hold through a full quarter; curator points usually reward duration",
  ],
  "Onchain Capital Allocator": [
    "Deposit into the allocator's flagship vaults and stay allocated",
    "Use the native deposit asset the team promotes",
    "Rebalance occasionally instead of one static dust deposit",
  ],
  RWA: [
    "Mint/hold the RWA product with a meaningful balance",
    "Use it as collateral in integrated lending markets if supported",
    "Complete any KYC/allowlist step early; RWA airdrops often gate on it",
  ],
  Yield: [
    "Deposit into the main strategy vaults and compound rewards",
    "Stay deposited through strategy rotations",
    "Use the protocol's own front-end, not only aggregators",
  ],
  "Yield Aggregator": [
    "Deposit into the main strategy vaults and compound rewards",
    "Stay deposited through strategy rotations",
    "Use the protocol's own front-end, not only aggregators",
  ],
  CDP: [
    "Mint the stablecoin against collateral and keep the position open",
    "Use the stablecoin in partner pools to show real circulation",
    "Maintain a safe collateral ratio through volatility",
  ],
};
const DEFAULT_FARM_PLAN = [
  "Use the product with real size on its main chain",
  "Keep activity spread across weeks, not a single burst",
  "Follow official channels and complete any points/quest program",
];

function farmPlan(category: string, chains: string[]): string[] {
  const base = FARM_PLANS[category] ?? DEFAULT_FARM_PLAN;
  const chainStep =
    chains.length > 1
      ? `Be active on at least two of its ${chains.length} chains (starts: ${chains.slice(0, 3).join(", ")})`
      : `Be active on ${chains[0] ?? "its main chain"} with a wallet you keep long-term`;
  return [...base, chainStep, "Track official announcements; snapshot dates are rarely announced in advance"];
}

const candidates = snapshot.filter(
  (p) =>
    (p.symbol === null || p.symbol === "-") &&
    !p.gecko_id &&
    typeof p.tvl === "number" &&
    p.tvl > 0 &&
    !EXCLUDED_CATEGORIES.has(p.category) &&
    !EXCLUDED_NAME.test(p.name),
);

const rows = candidates
  .map((p) => {
    const multiple = MULTIPLES[p.category] ?? DEFAULT_MULTIPLE;
    const base = (p.tvl as number) * multiple;
    return {
      name: p.name,
      category: p.category,
      chains: p.chains ?? [],
      tvlUsd: Math.round(p.tvl as number),
      change7dPct: p.change_7d,
      fdvTvlMultiple: multiple,
      impliedValueUsd: {
        low: Math.round(base * 0.5),
        base: Math.round(base),
        high: Math.round(base * 2),
      },
      url: p.url,
      twitter: p.twitter,
      description: p.description,
      farmPlan: farmPlan(p.category, p.chains ?? []),
    };
  })
  .sort((a, b) => b.impliedValueUsd.base - a.impliedValueUsd.base)
  .slice(0, 150)
  .map((row, i) => ({ rank: i + 1, ...row }));

const board = {
  generatedAt: new Date().toISOString(),
  source: "DefiLlama https://api.llama.fi/protocols (saved snapshot in data/protocols-snapshot.json)",
  method:
    "No token recorded = symbol null/'-' and no gecko_id. Excluded wrapped/staked/pegged products and CEX/bridge/staking/infra categories. Implied value = TVL x category FDV/TVL multiple (low 0.5x, high 2x).",
  protocolsScanned: snapshot.length,
  candidatesAfterFilters: candidates.length,
  rowCount: rows.length,
  rows,
};

writeFileSync(join(root, "board.json"), JSON.stringify(board, null, 2) + "\n");
console.log(
  `Scanned ${snapshot.length} protocols, ${candidates.length} candidates, wrote ${rows.length} rows to board.json`,
);
for (const r of rows.slice(0, 5)) {
  console.log(
    `#${r.rank} ${r.name} (${r.category}) TVL $${(r.tvlUsd / 1e6).toFixed(1)}M implied base $${(r.impliedValueUsd.base / 1e6).toFixed(1)}M`,
  );
}
