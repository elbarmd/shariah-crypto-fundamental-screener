# Shariah Crypto Fundamental Screener

Personal framework and tracker for evaluating cryptocurrency projects based on real business fundamentals, valuation (**FDV / Revenue**), **value accrual**, and Shariah compliance screening.

## Screening Criteria

### 1. Fundamentals & Valuation (Core)
- **Real Utility:** Focus on infrastructure, DePIN, L1/L2 networks, compute/AI, data, and middleware generating organic revenue from paying customers.
- **FDV / Revenue:** Measures how expensive a project's fully diluted valuation is relative to actual protocol revenue. Lower ratios relative to sector peers indicate stronger relative value.
- **Value Accrual:** Evaluates whether business revenue flows back to token holders (e.g., *buyback & burn* or *fee burn*), rather than purely *governance* tokens.
- **Dilution Risk:** Tracks circulating-to-FDV ratio, *token unlock* schedules, and annual supply inflation.

### 2. Shariah Screening Filter
- **No Riba:** Excludes interest-based lending/borrowing protocols and yield-bearing stablecoins.
- **No Gharar & Maysir:** Excludes perpetual DEXs, futures, options, prediction markets, and gambling.
- **No Pure Speculation:** Excludes memecoins without utility and hype-driven projects lacking real cash flow.

### 3. Tracking Tiers (Core vs. Early Asymmetric)
- **Core Value:** Established protocols with high, consistent revenue, strong liquidity, and proven value accrual.
- **Early Asymmetric:** Early-stage projects meeting four public signals:
  - **Active Team:** Recent GitHub commits (last 30–60 days), regular product releases, and responsive technical channels.
  - **Revenue Floor ($100K+/yr):** Proof of paying customers with growing quarter-over-quarter traction.
  - **Early Valuation:** Low FDV (e.g., under $50M) with manageable unlock and inflation pressure over the next 6–12 months.
  - **Early Value Accrual:** Clear, live tokenomics routing value to holders—even if absolute dollar amounts are still small.

---

## Sector-Specific FDV / Revenue Benchmarks

| Sector | Attractive (Value) | Fair / Neutral | Expensive (Rich) | Key Qualitative Check |
| :--- | :---: | :---: | :---: | :--- |
| **DePIN (Data / Hardware / Spatial)** | `< 20x` | `20x – 50x` | `> 50x` | B2B enterprise client retention & gross margin |
| **Compute / Decentralized AI** | `< 30x` | `30x – 80x` | `> 80x` | Sustained GPU/compute demand & burn-to-mint ratio |
| **L1 / Smart Contract Networks** | `< 50x` | `50x – 150x` | `> 150x` | Organic fee generation & developer retention |
| **Middleware / Interoperability / Data** | `< 25x` | `25x – 60x` | `> 60x` | Enterprise lock-in & direct fee capture |

> *Note:* For **Early Asymmetric** projects ($100K–$1M ARR), slightly higher multiples may be acceptable if quarter-over-quarter revenue growth exceeds 30–50%.

---

## Annual Dilution / Unlock Risk Rubric

| Risk Score | MC / FDV Ratio | 12-Month Supply Inflation | Unlock Profile | Action / Weighting |
| :--- | :---: | :---: | :--- | :--- |
| **Low (Green)** | `> 75%` | `< 5%` | Mostly circulated; minimal VC/team cliffs | Safe for **Core Value** sizing |
| **Moderate (Yellow)** | `40% – 75%` | `5% – 15%` | Linear vesting; steady ecosystem emissions | Require **revenue/burn** to outpace emissions |
| **High (Red)** | `< 40%` | `> 15%` | Heavy upcoming VC/team cliff unlocks | Cap as small **Early Asymmetric** bet or skip |

---

## Screener Template

| Project | Tier | Sector | Shariah Status | FDV (USD) | Annualized Revenue (USD) | FDV / Revenue | MC / FDV | Dilution Risk | Value Accrual Mechanism | Notes |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `Project A` | `Core Value` | `Sector` | `Pending` | `TBD` | `TBD` | `TBD` | `TBD` | `Low` | `e.g., Buyback & Burn` | `TBD` |
| `Project B` | `Early Asymmetric` | `Sector` | `Pending` | `TBD` | `TBD` | `TBD` | `TBD` | `Moderate` | `e.g., Fee Burn` | `TBD` |

---

## Roadmap
- [x] Initialize repository & `README.md` framework
- [x] Add **Core Value** vs. **Early Asymmetric** tracking tiers
- [x] Define sector-specific FDV/Revenue benchmarks
- [x] Add **Annual Dilution / Unlock Risk** scoring rubric
- [x] Build a clean dashboard (`index.html`) via GitHub Pages
- [x] Integrate automated Python script for public API data (DefiLlama / CoinGecko)

---

## Update Log
- **Day 1 (Dec 18, 2026):** Initialized `README.md` framework, fundamental criteria, Shariah filter, and blank screener template.
- **Day 2 (Dec 19, 2026):** Added **Early Asymmetric** tier criteria (active team check, $100K+ revenue floor, early FDV, early value accrual) and updated screener template.
- **Day 3 (Dec 20, 2026):** Added sector-specific **FDV / Revenue** benchmark table (DePIN, Compute/AI, L1, Middleware).
- **Day 4 (Dec 21, 2026):** Added **Annual Dilution / Unlock Risk** scoring rubric (Green/Yellow/Red) and updated the screener template column.
- **Day 5 (Dec 22, 2026):** Created initial `index.html` dashboard template displaying screening filters and placeholder project table.
- **Day 6 (Dec 24, 2026):** Updated roadmap/log and prepared `index.html` for live hosting via GitHub Pages.
- **Day 7 (Dec 25, 2026):** Created `fetch_data.py` script to pull live public market data (price, Market Cap, FDV, MC/FDV) from the CoinGecko API.
- **Day 8 (Dec 26, 2026):** Updated `README.md` roadmap and log to reflect automated data-fetching milestone.
- **Day 9 (Dec 27, 2026):** Created `watchlist.json` to centralize tracked Shariah-screened assets, tiers, sectors, and value accrual mechanisms.
- **Day 10 (Dec 28, 2026):** Refactored `fetch_data.py` to load token IDs and metadata dynamically from `watchlist.json`.
- **Day 11 (Dec 29, 2026):** Updated `README.md` Update Log with watchlist and dynamic script milestones.
- **Day 12 (Dec 30, 2026):** Upgraded `fetch_data.py` to pull annualized revenue from the DefiLlama API and calculate **FDV / Rev** multiples.
- **Day 13 (Dec 31, 2026):** Updated `README.md` Update Log with DefiLlama revenue integration milestone.
    
> **Disclaimer:** Public repository maintained strictly for personal research and educational purposes. Nothing here constitutes financial advice.
