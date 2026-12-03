
import os
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]

def post_ton_price():
    api = (
        "https://api.bybit.com/v5/market/tickers"
        "?category=spot&symbol=TONUSDT"
    )

    response = requests.get(api, timeout=20)
    response.raise_for_status()

    data = response.json()

    if data["retCode"] != 0:
        raise Exception(data["retMsg"])

    ticker = data["result"]["list"][0]

    price = float(ticker["lastPrice"])
    change = float(ticker["price24hPcnt"]) * 100

    arrow = "🟢" if change >= 0 else "🔴"

    time = datetime.now(
        ZoneInfo("Asia/Tehran")
    ).strftime("%H:%M")

    message = (
        "💎 TONCOIN LIVE PRICE\n"
        "━━━━━━━━━━━━━━\n"
        f"💵 Price: ${price:.4f}\n"
        f"📊 24H Change: {arrow} {change:.2f}%\n"
        "━━━━━━━━━━━━━━\n"
        f"🕒 Tehran Time: {time}\n"
        "🔄 Updates every 5 minutes"
    )

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    result = requests.post(
        url,
        data={"chat_id": CHANNEL_ID, "text": message},
        timeout=20
    )

    result.raise_for_status()
    print("TON price sent successfully!")

if __name__ == "__main__":
    post_ton_price()

  
