import os
import yfinance as yf
import requests


def get_stock_price(ticker_symbol):
    # Fetch the stock data
    stock = yf.Ticker(ticker_symbol)

    # Get the latest closing price
    # fast_info is a lightweight way to get current data in yfinance
    current_price = stock.fast_info['lastPrice']
    return round(current_price, 2)


def send_to_discord(price, ticker):
    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")

    if not webhook_url:
        print("Error: Webhook URL not found.")
        return

    # Format the message for Discord
    message = {
        "content": f"**❗️Nakamura Update❗️:** 📉 {ticker} is currently trading at **¥{price}**"
    }

    # Send the HTTP POST request to the webhook
    response = requests.post(webhook_url, json=message)

    if response.status_code == 204:
        print("Message sent successfully!")
    else:
        print(f"Failed to send message: {response.status_code}")


if __name__ == "__main__":
    ticker = "6030.T"  # Change this to your 4-digit code + .T
    price = get_stock_price(ticker)
    send_to_discord(price, ticker)
