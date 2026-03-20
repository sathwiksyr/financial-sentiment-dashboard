import requests
import pandas as pd
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("NEWSAPI_KEY")

COMPANIES = {
    "Apple": "AAPL",
    "Google": "GOOGL",
    "Microsoft": "MSFT",
    "Tesla": "TSLA",
    "Amazon": "AMZN"
}

all_articles = []

for company, ticker in COMPANIES.items():
    print(f"Fetching news for {company}...")
    
    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={company}&language=en&sortBy=publishedAt"
        f"&from={(datetime.now()-timedelta(days=25)).date()}"
        f"&apiKey={API_KEY}"
    )
    
    response = requests.get(url).json()
    print(f"{company} status:", response.get("status"), "| articles:", response.get("totalResults"))
    articles = response.get("articles", [])
    
    for article in articles[:50]:
        all_articles.append({
            "company": company,
            "ticker": ticker,
            "date": article["publishedAt"][:10],
            "headline": article["title"],
            "source": article["source"]["name"]
        })

df = pd.DataFrame(all_articles)
df.to_csv("data/news_raw.csv", index=False)
print(f"\nDone! Total articles saved: {len(df)}")
print(df.head())