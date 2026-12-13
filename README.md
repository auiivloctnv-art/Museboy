# Token Launch Radar

Entry draft for the make.fun bounty "Build the best token launch radar"
(https://make.fun/bounty/token-radar-01).

A ranked watchlist of protocols DefiLlama tracks that still record **no
token**, excluding wrapped/staked/pegged products, ranked by implied launch
value, with a per-protocol farm plan and an offline dashboard.

## What's here

- `main.ts` — Node 22.18+ program (TypeScript runs as-is) that regenerates
  `board.json` from the saved snapshot.
- `data/protocols-snapshot.json` — snapshot of
  https://api.llama.fi/protocols taken 2026-12-13.
- `board.json` — 150 ranked rows: name, category, chains, TVL, implied
  value (low/base/high), farm plan steps.
- `dashboard/index.html` — single static file, data embedded, works with no
  network. Board table, search, category/chain filters, click a row for the
  detail view with farm plan. Deep links: `?detail=<rank>`,
  `?category=<category>`, `?chain=<chain>`.
- `screenshots/` — see "Missing" below.
- `LICENSE` — MIT.

## Method

- **No token recorded**: DefiLlama `symbol` is null/`-` **and** no
  `gecko_id`. Of 9,241 protocols scanned, 2,207 passed the token filter
  before category/name exclusions.
- **Excluded**: categories whose TVL is custody, wrapped/staked product, or
  infra rather than farmable protocol usage — CEX, Liquid
  Staking/Restaking, Staking Pool, Bridge, Canonical Bridge, Restaked BTC,
  Restaking, Chain, Payments — plus names matching
  `wrapped|staked|staking|pegged|bitcoin`.
- **Implied launch value** = TVL × category FDV/TVL multiple (base case):
  Prediction Market 2.0×, Derivatives 1.0×, Dexs 0.8×, RWA 0.6×,
  Lending 0.5×, CDP/Yield/Basis Trading 0.4×, Onchain Capital Allocator and
  Collateral Markets 0.35×, Risk Curators 0.25×, default 0.4×.
  Low = 0.5× base, high = 2× base. This is a ranking heuristic, not a
  valuation promise: TVL is not revenue, and some listed protocols may
  never launch a token.
- **Farm plans** are category templates plus a chain-activity step; they
  describe genuine product usage, not sybil/wash activity.

Top of the board at snapshot time: Sentora Curator (~$642M implied base),
RocketSwap Anubis V2 (~$603M), Polymarket International (~$577M),
Steakhouse Financial (~$541M), Veda (~$441M).

## Run it

```sh
node main.ts            # Node 22.18+; regenerates board.json from the snapshot
open dashboard/index.html
```

To refresh the snapshot: `curl https://api.llama.fi/protocols -o
data/protocols-snapshot.json`, rerun `node main.ts`, then re-embed
`board.json` into the dashboard.

## Missing / honest gaps

- `vendor/makefun-board.ts` and `dossier.json` are **not included**. They
  come from the make.fun agent kit, which was not downloaded or run for this
  draft (the kit's external instructions had not passed a safety check).
  The entry is incomplete against the brief until those are added through
  the official kit flow.
- `screenshots/` is empty: no usable headless browser was available in the
  build environment (the bundled Chromium refuses to start under its
  domain policy). The dashboard supports `?detail=` / `?category=` deep
  links so the three required shots (board, detail, filtered) can be taken
  in any desktop browser in a minute.
- Nothing has been submitted; final submission needs the account owner's
  wallet signature.
