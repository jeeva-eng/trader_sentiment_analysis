# Trader Sentiment & Behavior Analysis

## Overview
This project analyzes how market sentiment (Fear vs Greed) affects trader behavior and profitability.

Using historical trading data and sentiment indicators, the project explores:

- Trader performance across sentiment regimes
- Behavioral differences in trading activity
- Position sizing patterns
- Trader archetypes using clustering
- A simple predictive model for trader profitability

A Streamlit dashboard is also provided to interactively explore the results.

---

# Dataset

Two datasets were used:

1. **Fear & Greed Index**
   - Market sentiment classification (Fear, Greed, Neutral)

2. **Historical Trading Data**
   - Trader accounts
   - Position sizes
   - Trade direction
   - Closed PnL

The datasets were merged using the **trade date**.

---

# Methodology

### Data Preparation
- Converted timestamps to daily date format
- Merged trading data with sentiment index
- Created derived metrics such as:
  - Daily PnL
  - Win rate
  - Trade frequency
  - Position size

### Performance Analysis
We evaluated trading performance using:

- Total PnL
- Average PnL
- Win Rate
- Drawdown Proxy (average loss per trade)

### Behavioral Analysis
Trader behavior was analyzed through:

- Trade frequency by sentiment
- Long vs Short ratio
- Position size variations

### Trader Segmentation
Traders were segmented using behavioral characteristics:

- Frequent vs Infrequent traders
- Consistent vs Inconsistent traders
- Large vs Small position traders

### Predictive Model
A **RandomForest model** was trained to predict next-day trader profitability using:

- Trade frequency
- Average position size
- Previous PnL

### Trader Clustering
KMeans clustering identified behavioral archetypes among traders.

---

# Key Insights

### Insight 1
Fear sentiment periods generated higher overall trading profitability due to increased market volatility.

### Insight 2
Traders become more aggressive during Greed sentiment by increasing trade frequency and position sizes.

### Insight 3
Frequent traders tend to produce lower average profitability, indicating possible overtrading behavior.

---

# Strategy Recommendations

### Strategy 1 — Trade More During Fear Markets
During Fear sentiment:

- Increase trading participation
- Focus on volatility-driven strategies
- Maintain moderate position sizes

### Strategy 2 — Reduce Aggressive Trading During Greed
During Greed sentiment:

- Reduce position sizes
- Avoid excessive trading
- Apply stricter risk management rules

---

# Dashboard

A lightweight Streamlit dashboard is provided to explore:

- PnL distribution
- Trade frequency
- Position size patterns

Run the dashboard:
