# Voaltility Pre and Post Purchasing - Salesforce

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

# Dates
start = "2024-04-13" 
end = "2026-04-13"

# Current Portfolio Volatility
port_prices = yf.download(port_holdings, start= start, end=end, interval="1wk", auto_adjust=True, progress=False)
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
annual_port_vol = f'{(annual_port_vol):.3%}' 

# Portfolio with PayPal Volatility
pypl_prices = yf.download(all_tickers, start= start, end=end, interval="1wk", auto_adjust=True, progress=False)
pypl_prices = pypl_prices["Close"] if isinstance(pypl_prices.columns, pd.MultiIndex) else pypl_prices.copy()
pypl_prices = pypl_prices.ffill().dropna(how="all")

# New Portfolio Returns
pypl_returns = pypl_prices.pct_change().dropna()

# CRM Weekly Covariance
weekly_pypl_cov = pypl_returns.cov()

# CRM Portfolio Volatility
weekly_crm_variance = new.values @ weekly_pypl_cov.values @ new.values
weekly_crm_vol = np.sqrt(weekly_crm_variance)

# CRM Portoflio
annual_crm_vol = weekly_crm_vol * np.sqrt(52)
annual_crm_vol = f'{(annual_crm_vol):.3%}'

# Current SPY Return
spy_prices = yf.download("SPY", start=start, end=end, interval="1wk", auto_adjust=True, progress=False)
spy_prices = spy_prices["Close"] if isinstance(spy_prices.columns, pd.MultiIndex) else spy_prices["Close"].copy()
spy_prices = spy_prices.ffill().dropna()

# SPY Weekly Returns
spy_returns = spy_prices.pct_change().dropna()

# Weekly SPY Variance
weekly_spy_var = spy_returns.var()

# Weekly SPY Volatility
weekly_spy_vol = np.sqrt(weekly_spy_var)

# Annualized SPY Volatility
annual_spy_vol = weekly_spy_vol * np.sqrt(52)
annual_spy_vol = f'{float(annual_spy_vol):.3%}'

print(f"Annual SPY Volatility: {annual_spy_vol}")
print(f"Annual Current Portfolio Volatility: {annual_port_vol}")
print(f"Annual With Salesforce Volatility: {annual_crm_vol}")

# Display the Portfolio Annual Volatility
fig, ax = plt.subplots()
ax.text(0.5,0.5,str(annual_spy_vol),fontsize = 45, ha = "center", va = "center", color="blue")
ax.axis("Off")
plt.show()
fig, ax = plt.subplots()
ax.text(0.5,0.5,str(annual_port_vol),fontsize = 45, ha = "center", va = "center", color="blue")
ax.axis("Off")
plt.show()
fig, ax = plt.subplots()
ax.text(0.5,0.5,str(annual_crm_vol),fontsize = 45, ha = "center", va = "center", color="blue")
ax.axis("Off")
plt.show()
