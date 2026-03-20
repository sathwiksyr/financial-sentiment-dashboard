import pandas as pd
import yfinance as yf
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

df_news = pd.read_csv("data/news_raw.csv")
print(f"Loaded {len(df_news)} articles")

df_news["sentiment_score"] = df_news["headline"].apply(
    lambda x: analyzer.polarity_scores(str(x))["compound"]
)
df_news["sentiment_label"] = df_news["sentiment_score"].apply(
    lambda x: "Positive" if x > 0.05 else ("Negative" if x < -0.05 else "Neutral")
)

df_news.to_csv("data/news_scored.csv", index=False)
print("Saved: data/news_scored.csv")

df_daily = df_news.groupby(["company", "ticker", "date"]).agg(
    avg_sentiment=("sentiment_score", "mean"),
    article_count=("headline", "count")
).reset_index()

TICKERS = df_news["ticker"].unique().tolist()
stock_rows = []

for ticker in TICKERS:
    print(f"Fetching stock data for {ticker}...")
    hist = yf.download(ticker, period="3mo", interval="1d", progress=False)
    hist = hist.reset_index()[["Date", "Close", "Volume"]]
    hist.columns = ["date", "close_price", "volume"]
    hist["date"] = hist["date"].astype(str).str[:10]
    hist["ticker"] = ticker
    stock_rows.append(hist)

df_stocks = pd.concat(stock_rows)

df_final = pd.merge(df_daily, df_stocks, on=["ticker", "date"], how="right")
df_final["price_change_pct"] = (
    df_final.groupby("ticker")["close_price"].pct_change() * 100
).round(2)
df_final["avg_sentiment"] = df_final["avg_sentiment"].round(4)
df_final["company"] = df_final.groupby("ticker")["company"].transform("first")

df_final.to_csv("data/final_dashboard_data.csv", index=False)
print(f"\nDone! Final rows: {len(df_final)}")
print(df_final.dropna(subset=["avg_sentiment"]).head(10))