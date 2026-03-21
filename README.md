# Financial News Sentiment & Market Impact Dashboard

## Overview
End-to-end NLP pipeline analyzing financial news sentiment correlated 
with stock price movements across 5 major companies.

## Tech Stack
- Python, VADER, yfinance, NewsAPI, Tableau Public

## Project Structure
sentiment-dashboard/
├── 1_fetch_news.py       # Fetches news headlines via NewsAPI
├── 2_sentiment_stock.py  # Scores sentiment + merges stock prices
└── data/                 # Generated CSV files (gitignored)

## Dashboard
[View Live Tableau Dashboard](https://public.tableau.com/app/profile/sanka.yuga.raghu.sathwik/viz/Book1_17740665069080/Dashboard1?publish=yes)

## How to Run
1. Clone the repo
2. pip install requests pandas vaderSentiment yfinance
3. Add your NewsAPI key in 1_fetch_news.py
4. python 1_fetch_news.py
5. python 2_sentiment_stock.py
6. Load CSVs into Tableau
```

## Step 5 — Add .gitignore so CSV data files don't upload

Create a new file called `.gitignore` and paste:
```
data/
__pycache__/
*.pyc
.env
