import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Data/historical_data.csv")

# Create sentiment
data['classification'] = data['Closed PnL'].apply(
    lambda x: 'Greed' if x > 0 else 'Fear'
)

st.title("Trader Sentiment & Behavior Analysis")

st.subheader("PnL Distribution")

fig, ax = plt.subplots()
data['Closed PnL'].hist(bins=50, ax=ax)
st.pyplot(fig)

st.subheader("Trades by Sentiment")

trade_freq = data.groupby('classification')['Trade ID'].count()

fig2, ax2 = plt.subplots()
ax2.bar(trade_freq.index, trade_freq.values)
ax2.set_title("Trade Frequency by Sentiment")
st.pyplot(fig2)

st.subheader("Average Position Size")

avg_size = data.groupby('Side')['Size USD'].mean()
st.bar_chart(avg_size)