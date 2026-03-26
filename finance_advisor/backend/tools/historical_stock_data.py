# backend/tools/historical_stock_data.py
"""
Historical Stock Data Tool - Query HDBK and other historical stock data from CSV files.
"""

import os
import csv
from datetime import datetime
from typing import Dict, Any, List, Optional
from pathlib import Path


# ---------------------------------------------------------
# File Paths
# ---------------------------------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
HISTORICAL_STOCKS_DIR = os.path.join(BASE_DIR, "data", "historical_stocks")


# ---------------------------------------------------------
# Load CSV Data
# ---------------------------------------------------------
def _load_csv_data(symbol: str) -> List[Dict[str, str]]:
    """Load historical data from CSV file for given stock symbol."""
    csv_file = os.path.join(HISTORICAL_STOCKS_DIR, f"{symbol}.csv")
    
    if not os.path.exists(csv_file):
        return []
    
    data = []
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
    except Exception as e:
        print(f"Error reading CSV for {symbol}: {e}")
        return []
    
    return data


def _parse_price(price_str: str) -> float:
    """Parse price string, handling commas and conversion to float."""
    try:
        # Remove commas and convert to float
        return float(price_str.replace(',', '').strip())
    except (ValueError, AttributeError):
        return 0.0


def _parse_volume(vol_str: str) -> float:
    """Parse volume string (e.g., '59.23M' -> 59230000)."""
    try:
        vol_str = vol_str.strip().upper()
        if 'M' in vol_str:
            return float(vol_str.replace('M', '')) * 1_000_000
        elif 'K' in vol_str:
            return float(vol_str.replace('K', '')) * 1_000
        else:
            return float(vol_str)
    except (ValueError, AttributeError):
        return 0.0


def _parse_change_percent(change_str: str) -> float:
    """Parse change percentage string (e.g., '2.27%' -> 2.27)."""
    try:
        return float(change_str.strip().replace('%', ''))
    except (ValueError, AttributeError):
        return 0.0


# ---------------------------------------------------------
# Query Functions
# ---------------------------------------------------------
def get_current_price(symbol: str) -> Dict[str, Any]:
    """Get the latest stock price for a symbol."""
    data = _load_csv_data(symbol)
    
    if not data:
        return {
            "status": "error",
            "message": f"No data found for symbol {symbol}",
            "symbol": symbol,
        }
    
    # First row is the latest
    latest = data[0]
    price = _parse_price(latest.get('Price', '0'))
    
    return {
        "status": "success",
        "symbol": symbol,
        "date": latest.get('Date', 'N/A'),
        "price": price,
        "open": _parse_price(latest.get('Open', '0')),
        "high": _parse_price(latest.get('High', '0')),
        "low": _parse_price(latest.get('Low', '0')),
        "volume": _parse_volume(latest.get('Vol.', '0')),
        "change_percent": _parse_change_percent(latest.get('Change %', '0')),
    }


def get_price_on_date(symbol: str, date_str: str) -> Dict[str, Any]:
    """Get stock price data for a specific date (format: DD-MM-YYYY)."""
    data = _load_csv_data(symbol)
    
    if not data:
        return {
            "status": "error",
            "message": f"No data found for symbol {symbol}",
            "symbol": symbol,
            "requested_date": date_str,
        }
    
    # Search for the date
    for record in data:
        if record.get('Date') == date_str:
            return {
                "status": "success",
                "symbol": symbol,
                "date": record.get('Date', 'N/A'),
                "price": _parse_price(record.get('Price', '0')),
                "open": _parse_price(record.get('Open', '0')),
                "high": _parse_price(record.get('High', '0')),
                "low": _parse_price(record.get('Low', '0')),
                "volume": _parse_volume(record.get('Vol.', '0')),
                "change_percent": _parse_change_percent(record.get('Change %', '0')),
            }
    
    return {
        "status": "error",
        "message": f"No data found for {symbol} on {date_str}",
        "symbol": symbol,
        "requested_date": date_str,
    }


def get_price_range(symbol: str, num_days: int = 30) -> Dict[str, Any]:
    """Get historical price data for the last N days."""
    data = _load_csv_data(symbol)
    
    if not data:
        return {
            "status": "error",
            "message": f"No data found for symbol {symbol}",
            "symbol": symbol,
        }
    
    # Get the last num_days records
    limit = min(num_days, len(data))
    historical = []
    
    for i in range(limit):
        record = data[i]
        historical.append({
            "date": record.get('Date', 'N/A'),
            "price": _parse_price(record.get('Price', '0')),
            "open": _parse_price(record.get('Open', '0')),
            "high": _parse_price(record.get('High', '0')),
            "low": _parse_price(record.get('Low', '0')),
            "volume": _parse_volume(record.get('Vol.', '0')),
            "change_percent": _parse_change_percent(record.get('Change %', '0')),
        })
    
    return {
        "status": "success",
        "symbol": symbol,
        "days_requested": num_days,
        "days_returned": len(historical),
        "historical_data": historical,
    }


def get_price_statistics(symbol: str, num_days: int = 60) -> Dict[str, Any]:
    """Get price statistics for the last N days."""
    data = _load_csv_data(symbol)
    
    if not data:
        return {
            "status": "error",
            "message": f"No data found for symbol {symbol}",
            "symbol": symbol,
        }
    
    limit = min(num_days, len(data))
    prices = []
    
    for i in range(limit):
        record = data[i]
        price = _parse_price(record.get('Price', '0'))
        if price > 0:
            prices.append(price)
    
    if not prices:
        return {
            "status": "error",
            "message": f"No valid price data for {symbol}",
            "symbol": symbol,
        }
    
    prices_sorted = sorted(prices)
    
    return {
        "status": "success",
        "symbol": symbol,
        "period_days": num_days,
        "current_price": prices[0],  # Latest is first
        "highest_price": max(prices),
        "lowest_price": min(prices),
        "average_price": sum(prices) / len(prices),
        "price_count": len(prices),
    }


def get_available_symbols() -> Dict[str, Any]:
    """Get list of available stock symbols."""
    try:
        if not os.path.exists(HISTORICAL_STOCKS_DIR):
            return {
                "status": "error",
                "message": "Historical stocks directory not found",
                "symbols": [],
            }
        
        symbols = []
        for filename in os.listdir(HISTORICAL_STOCKS_DIR):
            if filename.endswith('.csv'):
                symbol = filename.replace('.csv', '').upper()
                symbols.append(symbol)
        
        return {
            "status": "success",
            "symbols": sorted(symbols),
            "count": len(symbols),
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "symbols": [],
        }
