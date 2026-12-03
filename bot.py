
import os
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]

def post_gram_price():
    url = (
        "https://pro-api.coinmarketcap.com/"
        "public-api/v2/simple/price"
    )

    params = {
        "slug": "gram",
        "convert": "USD",
        "include_24h_change": "true",
        "include_last_updated": "true"
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    result = response.json()

    if result["status"]["error_code"] != 0:
        raise Exception(result["status"]["error_message"])

    coins = result["data"]
    gram = next(
        (coin for coin in coins if coin["slug"] == "gram"),
        None
    )

    if not gram:
        raise Exception("Gram not found")

    usd = next(
        q for q in gram["quotes"]
        if q["symbol"] == "USD"
    )

    price = float(usd["price"])
    change = float(usd["percent_change_24h"])

    arrow = "🟢" if change >= 0 else "🔴"
    time = datetime.now(
        ZoneInfo("Asia/Tehran")
    ).strftime("%H:%M")

    message = (
        "💎 GRAM LIVE PRICE\n"
        "━━━━━━━━━━━━━━\n"
        f"💵 Price: ${price:.4f}\n"
        f"📊 24H Change: {arrow} {change:.2f}%\n"
        "━━━━━━━━━━━━━━\n"
        f"🕒 Tehran Time: {time}\n"
        "🔄 Updates every 5 minutes"
    )

    telegram_url = (
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    )

    sent = requests.post(
        telegram_url,
        data={"chat_id": CHANNEL_ID, "text": message},
        timeout=20
    )

    sent.raise_for_status()
    print("GRAM price sent successfully!")

if __name__ == "__main__":
    post_gram_price()


  
