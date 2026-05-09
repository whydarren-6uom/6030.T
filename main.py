import os
import yfinance as yf
import requests


def get_stock_price(ticker_symbol):
    try:
        stock = yf.Ticker(ticker_symbol)

        # Using .history() is much more stable than .fast_info
        hist = stock.history(period="1d")

        if hist.empty:
            print(f"Warning: No data found for {ticker_symbol} today.")
            return None

        current_price = hist['Close'].iloc[-1]
        return round(current_price, 2)

    except Exception as e:
        print(f"Error fetching price from Yahoo Finance: {e}")
        return None


def send_to_discord(price, ticker):
    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")

    if not webhook_url:
        print("Error: Webhook URL not found. Please check your GitHub Secrets!")
        return

    if price is None:
        print("Skipping Discord message because we couldn't get a valid price.")
        return

    # Format the message for Discord
    message = {
        "content": f"**❗️NAKAMURA Update❗️:** 📉 {ticker} is currently trading at **¥{price}**"
    }

    # Send the HTTP POST request to the webhook
    response = requests.post(webhook_url, json=message)

    if response.status_code == 204:
        print("Message sent successfully!")
    else:
        print(
            f"Failed to send message: HTTP {response.status_code} - {response.text}")


if __name__ == "__main__":
    ticker = "6030.T"  # Change this to your 4-digit code + .T if needed
    price = get_stock_price(ticker)
    send_to_discord(price, ticker)
