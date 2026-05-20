# Binance Futures Testnet Trading Bot

A structured Python CLI application to interact with the Binance Futures Testnet (USDT-M). This bot allows you to place Market and Limit orders with proper logging and error handling, using the explicit Testnet base URL: `https://testnet.binancefuture.com`.

## Features

- **Market Orders**: Buy or Sell instantly at current market prices.
- **Limit Orders**: Buy or Sell at a specified price.
- **Enhanced CLI**: Beautiful console output using `Rich`.
- **Structured Logging**: All API requests and responses are logged to `logs/trading_bot.log`.
- **Error Handling**: Comprehensive handling for network issues and API errors.

## Project Structure

```text
binance-futures-bot/
├── src/
│   ├── client/
│   │   └── binance_client.py   # Binance API client layer
│   ├── cli/
│   │   └── interface.py        # Typer CLI commands and validation
│   └── utils/
│       ├── logger.py           # Logging configuration
│       └── config.py           # Environment variable management
├── logs/                       # Automated log storage
├── .env.example                # Template for API credentials
├── main.py                     # Application entry point
├── requirements.txt            # Project dependencies
└── README.md                   # Documentation
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- Binance Futures Testnet Account ([Register here](https://testnet.binancefuture.com/))

### 2. Installation
Clone the repository and install the dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
Copy the `.env.example` file to `.env` and add your API credentials:
```bash
cp .env.example .env
```
Edit `.env`:
```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

## Usage Examples

### Market BUY Order
```bash
python main.py market BUY BTCUSDT 0.001
```

### Limit SELL Order
```bash
python main.py limit SELL BTCUSDT 0.001 --price 65000
```

### Help
```bash
python main.py --help
```

## Logging
Logs are stored in `logs/trading_bot.log`. Each entry includes the timestamp, log level, and detailed request/response data.

## Assumptions
- The bot is strictly for the **Binance Futures Testnet**.
- Users have sufficient balance in their Testnet account (USDT-M).
- Quantities and symbols must comply with Binance's trading rules (e.g., minimum lot size).
# tadingbot
