# Market Capitalization Histogram - PayPal Pitch

import pandas as pd
import yfinance as yf
import numpy as np
import math
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import PercentFormatter

# Holdings and Weights
port_holdings = ["AMD", "AXP", "COST", "CPNG", "DUK", "EHC", "GE", "GEHC", "PM", "QCOM", "SPGI", "TMUS", "UNH", "WCN", "XYL"]
port_weights = [0.0996, 0.0927, 0.1386, 0.0319, 0.0549, 0.0516, 0.0598, 0.0537, 0.0691, 0.0448, 0.0572, 0.0817, 0.0365, 0.0824, 0.0455]


holdings = ["AMD", "AXP", "COST", "CPNG", "DUK", "EHC", "GE", "GEHC", "PM", "QCOM", "SPGI", "TMUS", "UNH", "WCN", "XYL"]
w_current = pd.Series({
    "AMD": 0.0996, "AXP": 0.0927, "COST": 0.1386, "CPNG": 0.0319, "DUK": 0.0549, "EHC": 0.0516, "GE": 0.0598, "GEHC": 0.0537, "PM": 0.0691, 
    "QCOM": 0.0448, "SPGI": 0.0572, "TMUS": 0.0817, "UNH": 0.0365, "WCN": 0.0824, "XYL": 0.0455}, dtype=float)

w_current = w_current / w_current.sum()

# Hypothetical Even Wegihting
all_tickers = holdings + ["PYPL"]
equal_weight = 1 / len(all_tickers)
w_pypl = pd.Series(
    [equal_weight] * len(all_tickers), index=all_tickers, dtype=float)

# Current Market Cap
tickers = {t: yf.Ticker(t) for t in port_holdings}

market_caps = {}    
for symbol, ticker in tickers.items():
    cap = (ticker.info.get("marketCap","N/A")) / (1e9)
    market_caps[symbol] = cap if isinstance(cap, (int, float)) else None


# PayPal Market Capitalization
pypl_ticker = "PYPL"
pypl_market_cap = yf.Ticker(pypl_ticker).info.get("marketCap","N/A")
pypl_market_cap_dict = {pypl_ticker:pypl_market_cap / (1e9)}

# Current Market Capitlization Historgram
cap_values_bil = [v for v in market_caps.values()]


print(pypl_market_cap / 1e9)

plt.figure(figsize=(8, 5)) 
plt.hist(cap_values_bil, bins=8, edgecolor="black") 
plt.title("Market Capitalization of Current Portfolio Holdings") 
plt.xlabel("Market Cap ($ Billions)") 
plt.ylabel("Number of Holdings")

plt.annotate(
    "PYPL Market Capitalization - 42.32 bn",
    xy=(67.6, 2.4),
    xytext=(104.5 + 40, 3.966 + 1),
    arrowprops=dict(arrowstyle="->", lw=5),
    fontsize=12,
    ha="left")

plt.tight_layout() 
plt.show()
