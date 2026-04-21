# Assignment Summary: Bitcoin Sentiment & Trader Performance Analysis

## Executive Summary
This analysis explores the relationship between Bitcoin market sentiment (Fear & Greed Index) and historical trader performance data from Hyperliquid. By merging daily sentiment scores with trader execution logs, we uncovered significant patterns in how market psychology influences trading success.

## Key Insights

### 1. The "Fear Alpha" Pattern
Traders on Hyperliquid perform significantly better during periods of **Extreme Fear** and **Fear** compared to periods of Greed.
*   **Extreme Fear Average Daily PnL:** ~$52,793
*   **Extreme Greed Average Daily PnL:** ~$23,817
*   **Greed Average Daily PnL:** ~$11,141

> [!TIP]
> This suggests that the most profitable opportunities on the exchange occur when the broader market is fearful, supporting a contrarian trading thesis.

### 2. Activity and Volume Dynamics
There is a negative correlation between market sentiment score and trading volume (`-0.26`).
*   **Higher Engagement in Fear:** Trade counts and USD volume are nearly **2x higher** during "Extreme Fear" than during "Greed".
*   **The "Greed Slump":** As market sentiment shifts towards Greed, both unique trader participation and total daily PnL tend to decline, indicating a possible "exhaustion" of profitable momentum.

### 3. Statistical Correlations
*   **Sentiment Score vs. Total PnL:** `-0.08` (Weak inverse relationship).
*   **Sentiment Score vs. Trade Count:** `-0.24` (Moderate inverse relationship).
*   **Volume USD vs. Trade Count:** `0.72` (Strong positive consistency in execution).

## Strategy Recommendations
1.  **Contrarian Bias:** Trading strategies that increase exposure during "Extreme Fear" (Value < 20) have historically yielded 2-3x higher returns than those initiated during Greed states.
2.  **Volume Sensitivity:** Traders should be aware that "Greed" periods often correlate with lower participation and lower total exchange-wide profit, which may indicate lower liquidity for large exits.

## Artifacts Produced
- **Processed Data:** `data/processed_merged_data.csv`
- **Performance Table:** `results/performance_by_sentiment.csv`
- **Visualizations:**
    - `results/pnl_distribution.png`: Boxplot showing the variance of PnL across sentiment regimes.
    - `results/sentiment_vs_pnl_timeseries.png`: Overlay of sentiment scores against the 7-day moving average of total PnL.
    - `results/avg_pnl_per_trader.png`: Bar chart highlighting the higher per-capita profit during Fear.

---
*Developed as part of the Assignment for Bitcoin Market Sentiment and Hyperliquid Trader Data.*
