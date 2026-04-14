# Correlation Calculations and Matrix for Salesforce (CRM)

import pandas as pd
import yfinance as yf
import numpy as np
import math
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import PercentFormatter

# Holdings and Weights - As of 4/13/2024
port_holdings = ["AMD", "AXP", "COST", "CPNG", "DUK", "EHC", "GE", "GEHC", "PM", "QCOM", "SPGI", "TMUS", "UNH", "WCN", "XYL"]
port_weights = pd.Series({
    "AMD": 0.1145, "AXP": 0.0942, "COST": 0.1333, "CPNG": 0.0330, "DUK": 0.0528, "EHC": 0.0537, "GE": 0.0617, "GEHC": 0.0537, "PM": 0.0643, "QCOM": 0.0427,
    "SPGI": 0.0555, "TMUS": 0.0719, "UNH": 0.0406, "WCN": 0.0809, "XYL": 0.0473}, dtype=float)
w_current = port_weights / port_weights.sum()

# Weighting based on 15 (n) holdings in the portfolio
all_tickers = port_holdings + ["CRM"]
equal_weight = 1 / len(all_tickers)
w_crm = pd.Series([equal_weight] * len(all_tickers), index=all_tickers, dtype=float)
paypayl_weight = pd.Series(1/16)
new_weight_scalar = 15/16
port_weights_new = pd.Series(port_weights)
new_weights_crm = pd.Series([new_weight_scalar] * port_weights_new)
new = pd.concat([new_weights_crm,paypayl_weight],ignore_index= True)


# Download 2 years of weekly prices
start = "2024-04-13" 
end = "2026-04-13"
raw_prices = yf.download(all_tickers,  start=start, end=end, interval="1wk", auto_adjust=True, progress=False)
prices = raw_prices["Close"] if isinstance(raw_prices.columns, pd.MultiIndex) else raw_prices.copy()
prices = prices.ffill().dropna(how="all")

# Weekly Returns
returns = prices.pct_change().dropna()

# keep only needed columns
returns = returns[[c for c in all_tickers if c in returns.columns]]

# CRM correlation vs each holding
pypl_corr = returns[w_current.index].corrwith(returns["CRM"]).sort_values().sort_values().round(3)

plt.figure(figsize=(7, max(4, len(pypl_corr) * 0.35)))
sns.heatmap(
    pypl_corr.to_frame(name="Correlation with CRM"),
    annot=True,
    fmt=".3f",
    cmap="RdYlGn_r",
    center=0,
    vmin=-1,
    vmax=1)

plt.title("Salesforce Correlation vs Current Holdings (Weekly Returns, Last 2 Years)")
plt.tight_layout()
plt.show()

