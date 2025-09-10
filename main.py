from fastapi import FastAPI
import yfinance as yf
import pandas as pd
import ta

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Binary Signal Bot (Upgrade) 🚀 running with RSI+MA+MACD+Bollinger"}

@app.get("/signal")
def signal():
    # Ambil data EUR/USD timeframe 5 menit
    data = yf.download("EURUSD=X", period="1d", interval="5m")
    close = data["Close"]

    # Hitung indikator
    rsi = ta.momentum.RSIIndicator(close).rsi().iloc[-1]
    ma = ta.trend.SMAIndicator(close, window=14).sma_indicator().iloc[-1]

    macd = ta.trend.MACD(close)
    macd_line = macd.macd().iloc[-1]
    signal_line = macd.macd_signal().iloc[-1]

    bb = ta.volatility.BollingerBands(close, window=20, window_dev=2)
    bb_high = bb.bollinger_hband().iloc[-1]
    bb_low = bb.bollinger_lband().iloc[-1]

    price = close.iloc[-1]

    # Logika sinyal multi-indikator
    decision = "NO TRADE"
    if rsi < 30 and price > ma and macd_line > signal_line and price <= bb_low:
        decision = "CALL 📈"
    elif rsi > 70 and price < ma and macd_line < signal_line and price >= bb_high:
        decision = "PUT 📉"

    return {
        "price": float(price),
        "rsi": float(rsi),
        "ma": float(ma),
        "macd_line": float(macd_line),
        "signal_line": float(signal_line),
        "bb_high": float(bb_high),
        "bb_low": float(bb_low),
        "signal": decision
    }
