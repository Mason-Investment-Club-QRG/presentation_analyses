# Correlation - for PayPal Pitch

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
pypl_weight = 1/(len(port_holdings) + 1)
all_tickers = sorted(set(list(w_current.index) + ["PYPL"]))

# Download 2 years of weekly prices
start = "2024-03-31" 
end = "2026-03-31"
raw_prices = yf.download(all_tickers,  start=start, end=end, interval="1wk", auto_adjust=True, progress=False)
prices = raw_prices["Close"] if isinstance(raw_prices.columns, pd.MultiIndex) else raw_prices.copy()
prices = prices.ffill().dropna(how="all")

# Weekly Returns
returns = prices.pct_change().dropna()

# keep only needed columns
returns = returns[[c for c in all_tickers if c in returns.columns]]

# PYPL correlation vs each holding
pypl_corr = returns[w_current.index].corrwith(returns["PYPL"]).sort_values()

plt.figure(figsize=(7, max(4, len(pypl_corr) * 0.35)))
sns.heatmap(
    pypl_corr.to_frame(name="Corr with PYPL"),
    annot=True,
    cmap="RdYlGn_r",
    center=0,
    vmin=-1,
    vmax=1)

plt.title("PayPal Correlation vs Current Holdings (Weekly Returns, Last 2 Years)")
plt.tight_layout()
plt.show()