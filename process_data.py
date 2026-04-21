import pandas as pd
import numpy as np

# Load data
print("reading files...")
fg = pd.read_csv('data/fear_greed_index.csv')
fg['date'] = pd.to_datetime(fg['date'])

# Historical trader data is huge, so using low_memory=False
trades = pd.read_csv('data/historical_data.csv', low_memory=False)

# Clean headers
trades.columns = trades.columns.str.strip()

# Change timestamp to date for merging
print("fixing timestamps...")
trades['date'] = pd.to_datetime(trades['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce').dt.normalize()
trades = trades.dropna(subset=['date'])

# Make sure PnL and Size are numbers
trades['Closed PnL'] = pd.to_numeric(trades['Closed PnL'], errors='coerce').fillna(0)
trades['Size USD'] = pd.to_numeric(trades['Size USD'], errors='coerce').fillna(0)

# Grouping by day to see total PnL and volume
print("merging...")
daily = trades.groupby('date').agg({
    'Closed PnL': ['sum', 'mean'],
    'Account': ['count', 'nunique'],
    'Size USD': 'sum'
}).reset_index()

# Flattening the multi-index columns
daily.columns = ['date', 'total_pnl', 'avg_pnl', 'trade_count', 'unique_traders', 'volume_usd']

# Join with sentiment index
final_data = pd.merge(daily, fg, on='date', how='inner')

# Done
final_data.to_csv('data/processed_merged_data.csv', index=False)
print("done processing. saved to data/processed_merged_data.csv")
