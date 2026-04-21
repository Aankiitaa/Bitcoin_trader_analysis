import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# load the merged data from the processing step
df = pd.read_csv('data/processed_merged_data.csv')
df['date'] = pd.to_datetime(df['date'])

# basic group by classification to see the pnl averages
print("calculating stats...")
stats = df.groupby('classification').agg({
    'total_pnl': ['mean', 'median', 'sum'],
    'trade_count': 'mean',
    'volume_usd': 'mean'
})
print(stats)
stats.to_csv('results/performance_by_sentiment.csv')

# check correlations between sentiment value and pnl
corr = df[['total_pnl', 'trade_count', 'volume_usd', 'value']].corr()
print("Correlation Matrix:")
print(corr)
corr.to_csv('results/correlation_matrix.csv')

# Plots
sns.set_style("whitegrid")

# 1. PnL by sentiment type
plt.figure(figsize=(10, 6))
sns.boxplot(x='classification', y='total_pnl', data=df, 
            order=['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed'])
plt.title('Daily Trader PnL vs Market Sentiment')
plt.savefig('results/pnl_distribution.png')

# 2. Sentiment vs PnL Timeline
fig, ax1 = plt.subplots(figsize=(12, 6))
ax2 = ax1.twinx()

# Sentiment in orange, PnL in blue
ax1.plot(df['date'], df['value'], color='orange', alpha=0.6, label='Sentiment Index')
ax2.plot(df['date'], df['total_pnl'].rolling(7).mean(), color='blue', label='PNL (7d MA)')

ax1.set_ylabel('Sentiment Value')
ax2.set_ylabel('Daily Total PnL (USD)')
plt.title('Bitcoin Sentiment vs Trader Performance (7-Day Moving Avg)')
plt.savefig('results/sentiment_vs_pnl_timeseries.png')

# 3. PnL per trader check
df['pnl_per_trader'] = df['total_pnl'] / df['unique_traders']
plt.figure(figsize=(10, 6))
sns.barplot(x='classification', y='pnl_per_trader', data=df, 
            order=['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed'])
plt.title('Average PnL per Trader per Sentiment Category')
plt.savefig('results/avg_pnl_per_trader.png')

print("plots saved in results folder.")
