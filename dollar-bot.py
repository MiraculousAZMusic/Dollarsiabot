import requests
import time
import os

TOKEN = os.environ.get("TOKEN")
CHANNEL_ID = "@Tehran_dollar_sia"

last_price = None

def get_dollar_price():
    url = "https://api.tgju.online/v1/market/indicator/price_dollar_rl"
    response = requests.get(url, timeout=10)
    data = response.json()
    return int(data["data"]["price"])

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHANNEL_ID,
        "text": text
    })

while True:
    try:
        price = get_dollar_price()

        if price != globals().get("last_price"):
            send_message(f"💵 قیمت دلار بازار آزاد:\n{price:,} تومان")
            last_price = price

        time.sleep(60)  # هر 1 دقیقه چک می‌کند

    except Exception as e:
        print("Error:", e)
        time.sleep(30)