# Bitcoin Sentiment & Trader Performance Analysis

This project explores the relationship between Bitcoin market sentiment (Fear & Greed Index) and actual trader performance data from the Hyperliquid exchange.

## Overview
The goal of this assignment was to find patterns between how traders perform and the broader market mood. I merged historical trader logs with the Fear/Greed index to see if metrics like PnL and volume change during different sentiment regimes.

## Key Findings
- **The Fear Factor:** Traders surprisingly perform better during 'Extreme Fear' and 'Fear' days than during 'Greed' days.
- **Volume Correlation:** There is a notable negative correlation between the sentiment score and trade volume, meaning traders are much more active when the market is panicking.
- **Profitability:** Average PnL per trader is highest when market sentiment is at its lowest.

## Project Structure
- `process_data.py`: Script to clean the raw CSVs and merge them on the date.
- `analysis.py`: Script to generate statistics and visualizations.
- `data/`: Contains the processed and merged dataset.
- `results/`: Contains the generated charts and correlation tables.

## How to Run
1. Install dependencies: `pip install pandas matplotlib seaborn`
2. Run the processing script: `python process_data.py`
3. Run the analysis script: `python analysis.py`

## Visualizations
The analysis produces the following plots in the `results/` folder:
- `pnl_distribution.png`: Boxplot of PnL across sentiment categories.
- `sentiment_vs_pnl_timeseries.png`: Timeline of sentiment vs. 7-day average PnL.
- `avg_pnl_per_trader.png`: Bar chart of average profitability per user.
