# Quick Start: Using HDBK Stock Data in Your Chatbot

## What Happened

✅ **HDBK Historical data CSV has been integrated** into your Finance Advisor project.

The chatbot can now answer questions about HDBK stock prices directly from the data file that contains 300+ days of historical trading data.

## File Structure Created

```
finance_advisor/
  ├── data/
  │   └── historical_stocks/
  │       └── HDBK.csv  ← Stock data (300+ trading days)
  ├── backend/
      ├── tools/
      │   └── historical_stock_data.py  ← New tool module
      └── mcp/
          └── server.py  ← Updated with 5 new stock tools
```

## How It Works

1. **User asks a question** in chat about HDBK stock
   - Example: "What is HDBK stock price today?"
   - Example: "Show me HDBK price for March 25, 2026"

2. **The LLM (AI) detects it's a stock query** and automatically calls the right tool:
   - `stock_current_price` → Latest price
   - `stock_price_on_date` → Price on specific date
   - `stock_historical_data` → Last N days price history
   - `stock_price_statistics` → High/low/average prices

3. **Tool retrieves data from HDBK.csv** and returns it

4. **Chatbot formats the response** in natural language

## Available Stock Data

The data includes:
- **Latest Date**: 25-03-2026 (Price: ₹782.30)
- **Oldest Date**: 27-01-2025
- **Data Points**: 300+ trading days
- **Fields**: Date, Price, Open, High, Low, Volume, Daily Change %

## Test It Out

Once you run the backend:

```bash
# Terminal 1: Start the backend
cd finance_advisor
python -m uvicorn backend.main:app --reload

# Terminal 2: Test via Python
import requests

response = requests.post("http://localhost:8000/chat", json={
    "session_id": "test_user",
    "message": "What is the current price of HDBK?"
})

print(response.json())
```

## Add More Stocks

To add more stock data (e.g., TCS, INFY):

1. Place CSV file in: `finance_advisor/data/historical_stocks/TCS.csv`
2. Use same format as HDBK.csv
3. That's it! The system auto-detects it.

## CSV Format Template

```csv
"Date","Price","Open","High","Low","Vol.","Change %"
"25-03-2026","782.30","768.20","794.80","768.20","59.23M","2.27%"
"24-03-2026","764.90","755.00","772.75","747.70","61.27M","2.79%"
```

**Rules**:
- Date format: DD-MM-YYYY
- Most recent date first (descending order)
- Volume: Use M for millions, K for thousands
- Change: Include % symbol

## Sample Queries Your Chatbot Can Handle

```
"What is HDBK stock price?"
→ Returns: Latest price ₹782.30, up 2.27%, Volume 59.23M

"What was HDBK price on 25-03-2026?"
→ Returns: Specific date price with OHLC data

"Show HDBK last 7 days"
→ Returns: Last 7 trading days with prices and trends

"What's the highest HDBK price in last 60 days?"
→ Returns: High ₹1,008.39, Low ₹744.15, Average ₹967

"What stocks do you have data for?"
→ Returns: List of available symbols (currently: HDBK)
```

## Technical Details

### New Tool Functions
- All tools in: `finance_advisor/backend/tools/historical_stock_data.py`
- All registered with MCP in: `finance_advisor/backend/mcp/server.py`
- Automatically available to the chat LLM

### Tool Capabilities
- **Flexible date parsing**: Handles DD-MM-YYYY format
- **Smart price parsing**: Removes commas, converts to float
- **Volume parsing**: Converts "59.23M" → 59,230,000
- **Error handling**: Returns friendly messages for missing data

### Auto-Discovery
- System automatically finds all `.csv` files in `historical_stocks/` folder
- No configuration needed
- New stocks are immediately available

## Support for Multiple Stocks

The system is designed to scale:
- Add TCS.csv → Users can ask "What is TCS price?"
- Add INFY.csv → Users can ask "Compare INFY and TCS"
- Add RELIANCE.csv → Stock analysis automatically works

Just drop CSV files in the right folder!

## Next Steps

1. ✅ HDBK data is integrated
2. ✅ Tools are registered and ready
3. 🔄 Start your backend server
4. 🧪 Test with: "What is the HDBK stock price?"
5. 📊 Add more stocks as needed

---

**Need more details?** See `HDBK_INTEGRATION.md` for comprehensive documentation.
