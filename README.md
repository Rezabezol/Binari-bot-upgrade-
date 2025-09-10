# 📈 Binary Signal Bot (Upgrade)

Bot analisis EUR/USD dengan kombinasi **RSI + MA + MACD + Bollinger Bands**.  
Lebih selektif → sinyal lebih jarang tapi akurasi bisa lebih tinggi (70–80%).  

## 🚀 Fitur
- Ambil data EUR/USD realtime (Yahoo Finance).
- Indikator: RSI, SMA, MACD, Bollinger Bands.
- Logika multi-filter untuk hasilkan sinyal.
- API berbasis FastAPI → akses via browser atau integrasi bot Telegram.
- Deploy otomatis ke Render (gratis).

---

## 🌐 Demo Endpoint
Setelah deploy, buka:
- `/` → cek status bot  
- `/signal` → dapetin sinyal terbaru  

Contoh:
```json
{
  "price": 1.0753,
  "rsi": 28.45,
  "ma": 1.0760,
  "macd_line": -0.0002,
  "signal_line": -0.0004,
  "bb_high": 1.0785,
  "bb_low": 1.0721,
  "signal": "CALL 📈"
}
```

---

## ⚡ Deploy ke Render
Klik tombol di bawah ini untuk langsung deploy:

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

---

## 🛠️ Jalankan Lokal (opsional)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
Lalu buka: [http://127.0.0.1:8000/signal](http://127.0.0.1:8000/signal)

---

## 📌 Catatan
- Bot ini untuk edukasi & latihan strategi trading.
- Tidak ada jaminan profit → gunakan dengan bijak!
