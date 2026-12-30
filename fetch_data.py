import urllib.request
import json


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


def print_screener_table(watchlist, market_data):
    meta_by_id = {item["id"]: item for item in watchlist}
    print(
        f"{'Project':<10} | {'Tier':<12} | {'Price':>9} | {'FDV ($M)':>9} | "
        f"{'MC/FDV':>7} | {'Ann. Rev ($M)':>13} | {'FDV/Rev':>8}"
    )
    print("-" * 86)
    for coin in market_data:
        cid = coin.get("id", "")
        meta = meta_by_id.get(cid, {})
        name = meta.get("symbol") or coin.get("name", "N/A")[:9]
        tier = meta.get("tier", "N/A")[:12]
        price = coin.get("current_price") or 0
        mc = (coin.get("market_cap") or 0) / 1_000_000
        fdv = (coin.get("fully_diluted_valuation") or 0) / 1_000_000
        mc_fdv = f"{(mc / fdv * 100):.1f}%" if fdv > 0 else "N/A"

        ann_rev = fetch_annualized_revenue(meta.get("defillama_slug"))
        if ann_rev and ann_rev > 0:
            rev_m = ann_rev / 1_000_000
            rev_str = f"${rev_m:.2f}M"
            fdv_rev_str = f"{(fdv / rev_m):.1f}x" if fdv > 0 else "N/A"
        else:
            rev_str = "N/A"
            fdv_rev_str = "N/A"

        print(
            f"{name:<10} | {tier:<12} | ${price:>8.2f} | {fdv:>9.1f} | "
            f"{mc_fdv:>7} | {rev_str:>13} | {fdv_rev_str:>8}"
        )


if __name__ == "__main__":
    watchlist = load_watchlist()
    token_ids = [item["id"] for item in watchlist]
    print(f"Fetching CoinGecko & DefiLlama data for {len(token_ids)} assets...\n")
    market_data = fetch_market_data(token_ids)
    print_screener_table(watchlist, market_data)
