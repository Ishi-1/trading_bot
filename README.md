
# Binance Futures Testnet Trading Bot (Python)

# Overview
This project is a Python-based CLI trading bot for placing orders on the Binance Futures USDT-M Testnet.
It was developed as part of a Python Developer Intern assignment to demonstrate clean code structure, API integration, command-line interfaces, logging, and defensive error handling.

# Features
 Place **Market** and **Limit** orders
 Supports **BUY** and **SELL**
 Binance Futures **USDT-M Testnet**
 Command-line interface (CLI)
 Input validation with clear error messages
 Logging of API requests, responses, and errors

### Advanced Features
Stop-Limit orders
Synthetic OCO (Futures-compatible design)
TWAP execution logic
Defensive error handling
Structured logging

# Project Structure
trading_bot/
│
├── bot/
│   │
│   ├── client.py
│   │   └── Handles Binance Futures Testnet API connection
│   │
│   ├── orders.py
│   │   └── Core order execution logic
│   │       - Market
│   │       - Limit
│   │       - Stop-Limit
│   │       - Synthetic OCO (logic-level)
│   │       - TWAP execution logic
│   │
│   ├── validators.py
│   │   └── Input validation before API calls
│   │
│   ├── retry.py
│   │   └── Retry logic for transient API/network failures
│   │
│   ├── exchange_info.py
│   │   └── Exchange metadata utilities
│   │       (defensive handling for testnet inconsistencies)
│   │
│   ├── logging_config.py
│   │   └── Centralized logging configuration
│   │
│   └── cli.py
│       └── Command-line interface (entry point)
│
├── logs/
│   └── bot.log
│       └── Application logs (orders, responses, errors)
│
├── venv/                ❌ (local only, NOT committed)
│
├── .env                 ❌ (local only, NOT committed)
│
├── .gitignore
│
├── requirements.txt
│
├── README.md
│
└── report.pdf


---
# Setup Instructions

1️⃣ Create a Binance Futures Testnet Account
Visit:
👉 https://testnet.binancefuture.com/
Log in using a GitHub or Binance account
Once logged in, navigate to API Management
2️⃣ Generate API Credentials
Create a new API key
Copy:
API Key
Secret Key
⚠️ These keys are for TESTNET only, not mainnet.

3️⃣ Enable Required Permissions

In API settings:

✅ Enable Futures Trading

❌ Do NOT enable withdrawals
This is sufficient for placing test orders
4️⃣ Create .env File (Required)
Inside the trading_bot/ root directory, create a file named:
.env
Add the following:
API_KEY=your_testnet_api_key_here
API_SECRET=your_testnet_secret_key_here
⚠️ Important rules:
Do not use quotes
Do not add spaces
Do not commit this file
.gitignore already excludes .env
5️⃣ How the API Keys Are Used
API keys are loaded securely using python-dotenv
This follows secure configuration best practices.
6️⃣ Verify API Setup (Sanity Check)
After setup, run:
python -m bot.cli --help
Then place a test order:
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
If no API error occurs, the setup is successful.
ℹ️ Notes on Testnet Behavior
Binance Futures Testnet may return minimal or empty responses
An empty {} response is expected
If no exception is thrown, the order is considered accepted
This behavior is handled defensively in the code and logged for traceability.

# test the bot

cd D:\Demo_trading_bot\trading_bot
python -m bot.cli

# Create a virtual environment (first time only)
py -m venv venv

# Activate the virtual environment
venv\Scripts\activate

py -m pip install tenacity

show CLI help
py -m bot.cli --help

# Run the Bot
1) market order example:
py -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 --verbose
2) limit order example:
py -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000 --verbose
3) stop-limit order example:
py -m bot.cli --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.01 --price 45000 --stop_price 45500 --verbose

# Resources Used 
Binance Futures API Documentation
Python standard libraries (argparse, logging)
python-binance SDK
Official Binance Testnet

###Logging

All order attempts, API responses, and errors are logged to:
logs/bot.log
Logs include:
Timestamps
Order requests
Raw API responses
Error traces

Assumptions Section (SHORT & CLEAR)

Include:
Binance Testnet may return empty {} responses
No exception = order accepted
Focus is execution, not strategy
OCO/TWAP not exposed via CLI intentionally

