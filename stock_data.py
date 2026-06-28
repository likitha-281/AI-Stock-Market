import yfinance as yf
import pandas as pd

stock = "TCS.NS"

data = yf.download(stock, period="5y")

# Remove MultiIndex if present
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Save CSV
data.to_csv("tcs_stock_data.csv")

print(data.head())

print("\nColumns:")
print(data.columns)