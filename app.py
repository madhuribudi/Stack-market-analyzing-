import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

stock = input("Enter stock symbol (TCS.NS / AAPL): ")

data = yf.download(stock, period="3mo", interval="1d")

if data.empty:
    print("Stock data not found!")
    exit()

data["SMA_5"] = data["Close"].rolling(5).mean()
data["SMA_20"] = data["Close"].rolling(20).mean()

print(data.tail())

plt.plot(data["Close"])
plt.plot(data["SMA_5"])
plt.plot(data["SMA_20"])

plt.show()
