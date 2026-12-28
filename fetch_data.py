import urllib.request
import json


def load_watchlist(path="watchlist.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def fetch_market_data(token_ids):
    ids = ",".join(token_ids)
    url = (
        f"https://api.coingecko.com/api/v3/coins/markets"
        f"?vs_currency=usd&ids={ids}&order=market_cap_desc"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def print_screener_table(watchlist, market_data):
    meta_by_id = {item["id"]: item for item in watchlist}
    print(f"{'Project':<16} | {'Tier':<12} | {'Price':>9} | {'MC ($M)':>9} | {'FDV ($M)':>9} | {'MC/FDV':>7}")
    print("-" * 78)
    for coin in market_data:
        cid = coin.get("id", "")
        meta = meta_by_id.get(cid, {})
        name = meta.get("symbol") or coin.get("name", "N/A")[:15]
        tier = meta.get("tier", "N/A")[:12]
        price = coin.get("current_price") or 0
        mc = (coin.get("market_cap") or 0) / 1_000_000
        fdv = (coin.get("fully_diluted_valuation") or 0) / 1_000_000
        ratio = f"{(mc / fdv * 100):.1f}%" if fdv > 0 else "N/A"
        print(f"{name:<16} | {tier:<12} | ${price:>8.2f} | {mc:>9.1f} | {fdv:>9.1f} | {ratio:>7}")


if __name__ == "__main__":
    watchlist = load_watchlist()
    token_ids = [item["id"] for item in watchlist]
    print(f"Fetching public market data for {len(token_ids)} watchlist assets...\n")
    market_data = fetch_market_data(token_ids)
    print_screener_table(watchlist, market_data)
