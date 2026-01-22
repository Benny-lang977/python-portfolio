# alerts.py

def check_alert(price: float, target: float, direction: str) -> bool:
    if direction == "above" and price >= target:
        return True
    if direction == "below" and price <= target:
        return True
    return False
# config.py

API_URL = "https://api.binance.com/api/v3/ticker/price"
CHECK_INTERVAL = 10  # seconds
# main.py

import time
from market import get_price
from alerts import check_alert
from config import CHECK_INTERVAL

def main():
    print("=== PRICE ALERT BOT ===")

    symbol = input("Enter symbol (e.g. BTCUSDT): ").upper()
    target_price = float(input("Enter target price: "))
    direction = input("Alert when price goes (above/below): ").lower()

    print("\nBot running... Press CTRL+C to stop.\n")

    while True:
        price = get_price(symbol)

        if price == -1:
            time.sleep(CHECK_INTERVAL)
            continue

        print(f"Current {symbol} price: {price}")

        if check_alert(price, target_price, direction):
            print("\n🚨 ALERT TRIGGERED 🚨")
            print(f"{symbol} price is {price}")
            break

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()# market.py

import requests
from config import API_URL

def get_price(symbol: str) -> float:
    try:
        response = requests.get(API_URL, params={"symbol": symbol})
        response.raise_for_status()
        data = response.json()
        return float(data["price"])
    except Exception as e:
        print(f"[ERROR] Failed to fetch price: {e}")
        return -1.0

requests
