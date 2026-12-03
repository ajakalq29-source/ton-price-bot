
import os
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]

def post_gram_price():
    url = "https://pro-api.coinmarketcap.com/public-api/v2/simple/price"

    params = {
        "id": "11419",
        "convert": "USD",
        "include_24h_change": "true"
    }

    response = requests.get(url, params=params, timeout=20)
    print("API HTTP:", response.status_code)
    response.raise_for_status()

    result = response.json()
    print("API response:", result)

    status = result.get("status", {})
    if str(status.get("error_code", "0")) != "0":
        raise Exception(
            "CoinMarketCap: " + str(status.get("error_message"))
        )

    coins = result.get("data", [])
    if not coins:
        raise Exception("Gram price data not found")

    gram = coins[0]
    quote = gram["quotes"][0]

    price = float(quote["price"])
    change = float(quote.get("percent_change_24h", 0))

    arrow = "🟢" if change >= 0 else "🔴"
    time = datetime.now(
        ZoneInfo("Asia/Tehran")
    ).strftime("%H:%M")

    message = (
        "💎 GRAM LIVE PRICE\n"
        "━━━━━━━━━━━━━━\n"
        f"💵 Price: ${price:.6f}\n"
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

    print("GRAM message sent successfully!")

if __name__ == "__main__":
    post_gram_price()



  
