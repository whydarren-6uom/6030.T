# 6030.T Stock Tracker 📈

A lightweight, serverless automation tool that fetches the latest stock price for Adventure Inc. (Tokyo Stock Exchange: 6030.T) and sends formatted updates directly to a Discord channel.

Built entirely with Python and GitHub Actions, this project requires zero 24/7 server hosting and utilizes Discord Webhooks for secure, bot-free message delivery.

## ✨ Features

- **100% Serverless:** Runs purely on GitHub Actions on a scheduled CRON timer.
- **Discord Webhook Integration:** Bypasses complex Discord bot permissions. Supports both standard text channels and nested forum threads.
- **Reliable Market Data:** Uses the `yfinance` library's historical data method to ensure stable, accurate closing prices from the Tokyo Stock Exchange.
- **Zero Running Costs:** Utilizes free GitHub Actions minutes and public Yahoo Finance data.

## 🛠️ Tech Stack

- **Python 3.12**
- **yfinance** (Market Data API)
- **Requests** (HTTP Webhook POST)
- **GitHub Actions** (CI/CD Scheduling)

## 🚀 Setup & Installation

### 1. Configure Your Discord Webhook

1. In your Discord server, go to **Channel Settings > Integrations > Webhooks**.
2. Create a new Webhook and copy the URL.
   - _Note: If posting to a Forum Channel, you will need to append `?thread_id=YOUR_THREAD_ID` to the end of the URL._

### 2. Set Up the Repository

1. Fork or clone this repository to your own GitHub account.
2. Go to your repository's **Settings > Secrets and variables > Actions**.
3. Create a new repository secret:
   - **Name:** `DISCORD_WEBHOOK_URL`
   - **Secret:** Paste your Discord Webhook URL here.

### 3. Customize the Schedule (Optional)

By default, the tracker is scheduled to run using UTC time. You can modify the run times by editing the `cron` schedule inside `.github/workflows/stock_update.yml`.

```yaml
schedule:
  # Example: Runs at 01:00, 03:00, 06:00, 08:00, 10:00 UTC
  - cron: "0 1,3,6,8,10 * * *"
```
