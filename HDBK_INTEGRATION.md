# HDBK Stock Data Integration Guide

## Overview
The HDBK historical stock data has been successfully integrated into the Finance Advisor chatbot. The system can now respond to queries about HDBK stock prices using the actual historical data from the CSV file.

## What Was Added

### 1. Data Files
- **Location**: `finance_advisor/data/historical_stocks/HDBK.csv`
- **Contents**: Historical daily stock data for HDBK with 300+ trading days
- **Columns**: Date, Price, Open, High, Low, Volume, Change %
- **Date Range**: From 27-01-2025 to 25-03-2026 (most recent first)

### 2. Tool Implementation
- **File**: `finance_advisor/backend/tools/historical_stock_data.py`
- **Functions**:
  - `get_current_price(symbol)` - Get latest stock price
  - `get_price_on_date(symbol, date_str)` - Get price on specific date
  - `get_price_range(symbol, num_days)` - Get historical data for N days
  - `get_price_statistics(symbol, num_days)` - Get price statistics
  - `get_available_symbols()` - List available stocks

### 3. MCP Tool Registration
- **File**: `finance_advisor/backend/mcp/server.py`
- **Registered Tools**:
  - `stock_current_price` - Get current HDBK price
  - `stock_historical_data` - Get 30+ days of history (customizable)
  - `stock_price_on_date` - Get price for specific date
  - `stock_price_statistics` - Get high/low/average prices
  - `available_stocks` - List available stock symbols

## How the Chatbot Uses This

The LLM (Language Model) in the chat system can now:
1. Automatically detect when users ask about HDBK stock prices
2. Call the appropriate tool to retrieve data
3. Format the response in a user-friendly way

### Example User Queries

The chatbot can now handle queries like:
- "What is HDBK stock price today?"
- "What was HDBK price on 25-03-2026?"
- "Show me HDBK price history for the last 60 days"
- "What are the high and low prices of HDBK?"
- "Compare HDBK prices between different dates"

## Usage Examples

### Get Current Price
```python
from finance_advisor.backend.tools.historical_stock_data import get_current_price

price_data = get_current_price("HDBK")
# Returns:
# {
#   "status": "success",
#   "symbol": "HDBK",
#   "date": "25-03-2026",
#   "price": 782.30,
#   "open": 768.20,
#   "high": 794.80,
#   "low": 768.20,
#   "volume": 59230000,
#   "change_percent": 2.27
# }
```

### Get Historical Data
```python
from finance_advisor.backend.tools.historical_stock_data import get_price_range

history = get_price_range("HDBK", num_days=30)
# Returns data for last 30 trading days with prices, volume, and changes
```

### Get Statistics
```python
from finance_advisor.backend.tools.historical_stock_data import get_price_statistics

stats = get_price_statistics("HDBK", num_days=60)
# Returns: highest, lowest, average, current prices for the period
```

## Adding More Stocks

To add more stocks to the system:
1. Place the CSV file in `finance_advisor/data/historical_stocks/` folder
2. Use the same CSV format with columns: Date, Price, Open, High, Low, Vol., Change %
3. Name the file as `{SYMBOL}.csv` (e.g., `TCS.csv`, `INFY.csv`)
4. No code changes needed - the tools will automatically detect and use the new data!

## CSV Format Requirements

```csv
"Date","Price","Open","High","Low","Vol.","Change %"
"25-03-2026","782.30","768.20","794.80","768.20","59.23M","2.27%"
```

- **Date**: DD-MM-YYYY format
- **Price/Open/High/Low**: Numeric values (commas allowed, will be parsed)
- **Vol.**: Volume in M (millions) or K (thousands) format
- **Change %**: Percentage with % symbol

## API Integration

The tools are automatically available through the chat API:
- Endpoint: `/chat`
- The LLM will automatically call stock tools when users ask about prices
- No manual tool invocation needed from the frontend

## Testing

To test the integration:
1. Start the backend server
2. Send a chat message asking about HDBK stock: "What is HDBK stock price?"
3. The system should automatically:
   - Detect the stock query
   - Call the `stock_current_price` tool
   - Return the latest price data
   - Format it in a conversational response

## Notes

- Dates in queries should be in DD-MM-YYYY format
- Stock symbols are case-insensitive (HDBK, hdbk, HdBk all work)
- The system handles parsing of numbers with commas and volume formats
- If historical data for a date is not found, a friendly error is returned
