# Volatility - PayPal Pitch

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
w_pypl = pd.Series([equal_weight] * len(all_tickers), index=all_tickers, dtype=float)

paypayl_weight = pd.Series(1/16)
new_weight_scalar = 15/16
port_weights_new = pd.Series(port_weights)
new_weights_pypl = pd.Series([new_weight_scalar] * port_weights_new)

new = pd.concat([new_weights_pypl,paypayl_weight],ignore_index= True)


# Dates
start = "2024-03-31" 
end = "2026-03-31"

# Current Portfolio Volatility
port_prices = yf.download(holdings, start= start, end=end, interval="1wk", auto_adjust=True, progress=False)
port_prices = port_prices["Close"] if isinstance(port_prices.columns, pd.MultiIndex) else port_prices.copy()
port_prices = port_prices.ffill().dropna(how="all")

# Portfolio Returns
port_returns = port_prices.pct_change().dropna()

# Weekly Covariance
weekly_port_cov = port_returns.cov()

# Weekly Portfolio Volatility
weekly_port_var = w_current.values @ weekly_port_cov.values @ w_current.values
weekly_port_vol = np.sqrt(weekly_port_var)

# Annualized Portfolio Volatility
annual_port_vol = weekly_port_vol * np.sqrt(52)

# Portfolio with PayPal Volatility
pypl_prices = yf.download(all_tickers, start= start, end=end, interval="1wk", auto_adjust=True, progress=False)
pypl_prices = pypl_prices["Close"] if isinstance(pypl_prices.columns, pd.MultiIndex) else pypl_prices.copy()
pypl_prices = pypl_prices.ffill().dropna(how="all")

# New Portfolio Returns
pypl_returns = pypl_prices.pct_change().dropna()

# PYPL Weekly Covariance
weekly_pypl_cov = pypl_returns.cov()

# PYPL Portfolio Volatility
weekly_pypl_variance = new.values @ weekly_pypl_cov.values @ new.values
weekly_pypl_vol = np.sqrt(weekly_pypl_variance)

# PYPL
annual_pypl_vol = weekly_pypl_vol * np.sqrt(52)

# Graph - Output
vol_values = [round(annual_port_vol, 3), round(annual_pypl_vol, 3)]
labels = ["Current Portfolio", "Portfolio + PYPL"]
fig, ax = plt.subplots(figsize=(12, 8))
bars = ax.bar(labels, vol_values)
ax.set_title("Annualized Portfolio Volatility")
ax.set_ylabel("Standard Deviation (Decimal)")
for bar, val in zip(bars, vol_values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.002,
        f"{val:.3f}",
        ha="center",
        va="bottom",
        fontsize=11)
plt.tight_layout()
plt.show()
