import urllib.request
import json
from datetime import datetime, timezone


def load_watchlist(path="watchlist.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_market_data(token_ids):
    ids = ",".join(token_ids)
    url = (
        f"https://api.coingecko.com/api/v3/coins/markets"
        f"?vs_currency=usd&ids={ids}&order=market_cap_desc"
    )
    return fetch_json(url)


def fetch_annualized_revenue(slug):
    if not slug:
        return None
    try:
        url = f"https://api.llama.fi/summary/fees/{slug}?dataType=dailyRevenue"
        data = fetch_json(url)
        rev_30d = data.get("total30d")
        if rev_30d is not None:
            return rev_30d * 12
        rev_24h = data.get("total24h")
        if rev_24h is not None:
            return rev_24h * 365
    except Exception:
        return None
    return None


def build_screener_rows(watchlist, market_data):
    meta_by_id = {item["id"]: item for item in watchlist}
    rows = []
    for coin in market_data:
        cid = coin.get("id", "")
        meta = meta_by_id.get(cid, {})
        price = coin.get("current_price") or 0
        mc = coin.get("market_cap") or 0
        fdv = coin.get("fully_diluted_valuation") or 0
        mc_fdv = round((mc / fdv) * 100, 1) if fdv > 0 else None

        ann_rev = fetch_annualized_revenue(meta.get("defillama_slug"))
        fdv_rev = round(fdv / ann_rev, 1) if (ann_rev and ann_rev > 0 and fdv > 0) else None

        rows.append({
            "id": cid,
            "symbol": meta.get("symbol") or coin.get("symbol", "").upper(),
            "name": meta.get("name") or coin.get("name", "N/A"),
            "tier": meta.get("tier", "N/A"),
            "sector": meta.get("sector", "N/A"),
            "shariah_status": meta.get("shariah_status", "Pending Review"),
            "value_accrual": meta.get("value_accrual", "N/A"),
            "price_usd": price,
            "market_cap_usd": mc,
            "fdv_usd": fdv,
            "mc_fdv_pct": mc_fdv,
            "annualized_revenue_usd": ann_rev,
            "fdv_to_revenue": fdv_rev,
        })
    return rows


def save_json(rows, path="data.json"):
    payload = {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "assets": rows,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


def print_screener_table(rows):
    print(
        f"{'Project':<10} | {'Tier':<12} | {'Price':>9} | {'FDV ($M)':>9} | "
        f"{'MC/FDV':>7} | {'Ann. Rev ($M)':>13} | {'FDV/Rev':>8}"
    )
    print("-" * 86)
    for r in rows:
        fdv_m = r["fdv_usd"] / 1_000_000
        mc_fdv_str = f"{r['mc_fdv_pct']:.1f}%" if r["mc_fdv_pct"] is not None else "N/A"
        rev_str = (
            f"${r['annualized_revenue_usd'] / 1_000_000:.2f}M"
            if r["annualized_revenue_usd"]
            else "N/A"
        )
        fdv_rev_str = f"{r['fdv_to_revenue']:.1f}x" if r["fdv_to_revenue"] is not None else "N/A"
        print(
            f"{r['symbol']:<10} | {r['tier'][:12]:<12} | ${r['price_usd']:>8.2f} | "
            f"{fdv_m:>9.1f} | {mc_fdv_str:>7} | {rev_str:>13} | {fdv_rev_str:>8}"
        )


if __name__ == "__main__":
    watchlist = load_watchlist()
    token_ids = [item["id"] for item in watchlist]
    print(f"Fetching CoinGecko & DefiLlama data for {len(token_ids)} assets...\n")
    market_data = fetch_market_data(token_ids)
    rows = build_screener_rows(watchlist, market_data)
    print_screener_table(rows)
    save_json(rows)
    print("\nSaved output to data.json")
