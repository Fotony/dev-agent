#!/usr/bin/env python3
"""
Dashboard Data Updater
Обновляет dashboard-data.json каждые 60 секунд с реальными данными
"""

import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

DATA_FILE = "/Users/claw/.openclaw/workspace/agents/dev-agent/dashboard-data.json"
FLINT_FILE = "/Users/claw/.openclaw/workspace/agents/dev-agent/flint-insights.json"

def fetch_json(url, timeout=10):
    """Fetch JSON from URL with error handling"""
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return json.loads(response.read().decode('utf-8'))
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def get_crypto_prices():
    """Get crypto prices from CoinGecko"""
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd&include_24hr_change=true"
    data = fetch_json(url)
    if data:
        return {
            "bitcoin": {
                "symbol": "BTC",
                "price_usd": data.get("bitcoin", {}).get("usd", 0),
                "change_24h": data.get("bitcoin", {}).get("usd_24h_change", 0),
                "high_24h": 0,  # Need separate API call
                "low_24h": 0
            },
            "ethereum": {
                "symbol": "ETH",
                "price_usd": data.get("ethereum", {}).get("usd", 0),
                "change_24h": data.get("ethereum", {}).get("usd_24h_change", 0),
                "high_24h": 0,
                "low_24h": 0
            },
            "solana": {
                "symbol": "SOL",
                "price_usd": data.get("solana", {}).get("usd", 0),
                "change_24h": data.get("solana", {}).get("usd_24h_change", 0),
                "high_24h": 0,
                "low_24h": 0
            }
        }
    return None

def get_gnk_price():
    """Get GNK price"""
    url = "https://api.coingecko.com/api/v3/simple/price?ids=game-credits&vs_currencies=usd&include_24hr_change=true"
    data = fetch_json(url)
    if data and "game-credits" in data:
        return {
            "price_usd": data["game-credits"]["usd"],
            "change_24h": data["game-credits"].get("usd_24h_change", 0)
        }
    return None

def get_fear_greed():
    """Get Fear & Greed Index"""
    url = "https://api.alternative.me/fng/?limit=1"
    data = fetch_json(url)
    if data and data.get("data"):
        fng = data["data"][0]
        return {
            "value": int(fng["value"]),
            "label": fng["value_classification"]
        }
    return None

def get_usd_rub():
    """Get USD/RUB rate"""
    url = "https://open.er-api.com/v6/latest/USD"
    data = fetch_json(url)
    if data and data.get("rates"):
        return data["rates"].get("RUB", 0)
    return None

def load_existing_data():
    """Load existing data to preserve some fields"""
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except:
        return None

def load_flint_insights():
    """Load Flint insights from file"""
    try:
        with open(FLINT_FILE, 'r') as f:
            return json.load(f)
    except:
        return {
            "title": "Flint Research Analysis",
            "last_updated": datetime.now().isoformat(),
            "summary": "Ожидание данных от агента Flint...",
            "key_points": ["Нет данных"],
            "risk_level": "Unknown",
            "confidence": 0
        }

def update_dashboard():
    """Main update function"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Updating dashboard data...")
    
    # Load existing data
    existing = load_existing_data() or {}
    
    # Fetch new data
    crypto = get_crypto_prices()
    gnk = get_gnk_price()
    fear_greed = get_fear_greed()
    usd_rub = get_usd_rub()
    flint = load_flint_insights()
    
    # Build new data structure
    now = datetime.now(timezone(timedelta(hours=3)))
    
    new_data = {
        "timestamp": now.isoformat(),
        "system": existing.get("system", {}),
        "crypto": crypto or existing.get("crypto", {}),
        "defi": existing.get("defi", {}),
        "geopolitics": {
            "gold": existing.get("geopolitics", {}).get("gold", {}),
            "oil_brent": existing.get("geopolitics", {}).get("oil_brent", {}),
            "usd_rub": usd_rub or existing.get("geopolitics", {}).get("usd_rub", 0),
            "m2_supply": existing.get("geopolitics", {}).get("m2_supply", {}),
            "fear_greed": fear_greed or existing.get("geopolitics", {}).get("fear_greed", {}),
            "iran_alert": existing.get("geopolitics", {}).get("iran_alert", {})
        },
        "fomc": existing.get("fomc", {}),
        "gnk": {
            "price_usd": gnk["price_usd"] if gnk else existing.get("gnk", {}).get("price_usd", 0),
            "change_24h": gnk["change_24h"] if gnk else existing.get("gnk", {}).get("change_24h", 0),
            "market_cap_m": existing.get("gnk", {}).get("market_cap_m", 0),
            "volume_24h_m": existing.get("gnk", {}).get("volume_24h_m", 0),
            "target_entry": 0.60,
            "progress_to_target_pct": existing.get("gnk", {}).get("progress_to_target_pct", 0)
        },
        "flint_insights": flint
    }
    
    # Save to file
    with open(DATA_FILE, 'w') as f:
        json.dump(new_data, f, indent=2)
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Dashboard updated successfully")
    print(f"  - BTC: ${new_data['crypto'].get('bitcoin', {}).get('price_usd', 'N/A')}")
    print(f"  - ETH: ${new_data['crypto'].get('ethereum', {}).get('price_usd', 'N/A')}")
    print(f"  - SOL: ${new_data['crypto'].get('solana', {}).get('price_usd', 'N/A')}")
    return new_data

if __name__ == "__main__":
    # Run once
    update_dashboard()
