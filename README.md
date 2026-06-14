#Binance Futures Trading Bot

#Overview

A Python command-line application to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

#Features

- MARKET Order
- LIMIT Order
- BUY / SELL Support
- CLI Input Validation
- Structured Project Design
- Logging
- Exception Handling

#Setup

pip install -r requirements.txt

Create a ".env" file:

API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
BASE_URL=https://testnet.binancefuture.com

#How to Run

MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 110000

#Assumptions

- The application is intended for Binance Futures Testnet.
- Valid API credentials are expected to be configured.
- The API layer is modular and reusable.

#Project Structure

- bot/client.py
- bot/orders.py
- bot/validators.py
- bot/logging_config.py
- cli.py
