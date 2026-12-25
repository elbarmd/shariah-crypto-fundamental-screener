import urllib.request
import json

# Daftar token ID CoinGecko (bisa ditambah sesuai watchlist syariah)
TOKENS = ["near", "render-token", "quant-network", "bittensor"]


def fetch_market_data(token_ids):
    ids = ",".join(token_ids)
    url = (
        f"https://api.coingecko.com/api/v3/coins/markets"
        f"?vs_currency=usd&ids={ids}&order=market_cap_desc"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def print_screener_table(data):
    print(f"{'Project':<16} | {'Price':>10} | {'MC ($M)':>10} | {'FDV ($M)':>10} | {'MC/FDV':>8}")
    print("-" * 68)
    for coin in data:
        name = coin.get("name", "N/A")[:15]
        price = coin.get("current_price") or 0
        mc = (coin.get("market_cap") or 0) / 1_000_000
        fdv = (coin.get("fully_diluted_valuation") or 0) / 1_000_000
        ratio = f"{(mc / fdv * 100):.1f}%" if fdv > 0 else "N/A"
        print(f"{name:<16} | ${price:>9.2f} | {mc:>10.1f} | {fdv:>10.1f} | {ratio:>8}")


if __name__ == "__main__":
    print("Fetching public market data from CoinGecko...\n")
    market_data = fetch_market_data(TOKENS)
    print_screener_table(market_data)
