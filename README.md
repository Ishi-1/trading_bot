
# Binance Futures Testnet Trading Bot (Python)

# Overview
This project is a Python-based trading bot that places orders on the **Binance Futures Testnet (USDT-M)**.  
It was developed as part of a **Python Developer Intern assignment** to demonstrate clean code structure, API integration, CLI usage, logging, and error handling.

 This project uses **Binance Testnet 

# Features
 Place **Market** and **Limit** orders
 Supports **BUY** and **SELL**
 Binance Futures **USDT-M Testnet**
 Command-line interface (CLI)
 Input validation with clear error messages
 Logging of API requests, responses, and errors

### Bonus Features
STOP-LIMIT order support
Interactive menu-based UI
Enhanced CLI user experience

# Project Structure
binance-futures-trading-bot/
│
├── bot/
│ ├── init.py
│ ├── client.py # Binance client setup
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ ├── logging_config.py # Logging configuration
│ └── cli.py # CLI entry point
│
├── logs/ # Log files (ignored in Git)
├── .env # API keys (ignored in Git)
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE

---

## ⚙️ #Setup Instructions

# Clone the Repository
powershell terminal in VS code
git clone https://github.com/Ishi-1/trading_bot.git
cd binance-futures-trading-bot
# Install Dependencies
py -m pip install python-dotenv
py -m pip install python-binance

# Create a virtual environment
py -m venv venv
venv\Scripts\activate

# Signup for Binance Testnet
Go to https://testnet.binancefuture.com/en/futures/BTCUSDT and create an account.

# Configure API Keys

# Run the Bot
py -m bot.cli --help (show help message)
Press 1 for CLI args, 2 for Interactive Mode
py -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
py -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 30000
py -m bot.cli --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.01 --stop_price 29500 --price 29450

# Technologies Used
Python 3.x
python-binance
argparse
python-dotenv
Logging module
