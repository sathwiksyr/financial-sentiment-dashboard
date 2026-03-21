# 📰 Financial News Sentiment & Market Impact Dashboard

![Python](https://img.shields.io/badge/Language-Python-blue)
![NLP](https://img.shields.io/badge/NLP-VADER-green)
![Tableau](https://img.shields.io/badge/Viz-Tableau-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

A **financial data analytics pipeline that fetches real-time news headlines, scores sentiment using NLP, and correlates results with live stock price movements** across 5 major companies.

The project demonstrates how **AI-driven sentiment analysis can generate actionable insights** for financial decision-making by connecting news signals to market behavior.

---

## 🚨 Real World Problem

Financial markets are heavily influenced by news — a single headline can move a stock price by several percentage points within minutes.

Managing this without a structured analytical system causes:

- Inability to quantify how news sentiment impacts stock prices
- No visibility into which companies are receiving negative media coverage
- Missed signals for data-driven investment and business decisions
- Manual, time-consuming process of reading hundreds of articles daily
- No correlation between media trends and market performance data

Analysts and businesses need an **automated pipeline** that continuously monitors news sentiment and maps it directly to market movements in real time.

---

## ✅ Solution

This project builds an end-to-end automated pipeline that:

- Fetches 250+ financial headlines daily across 5 companies via NewsAPI
- Scores each headline using VADER NLP sentiment analysis
- Pulls real-time stock price and volume data using yFinance
- Merges both datasets and calculates daily sentiment vs price change correlation
- Visualizes all findings in an interactive 3-view Tableau dashboard

**Key Finding:** Amazon showed the highest positive sentiment score (0.28) while Google and Microsoft trended negative — on the same trading day all showed price declines, confirming negative market sentiment across the tech sector.

---

## 📊 Live Dashboard

🔗 [View on Tableau Public](https://public.tableau.com/app/profile/sanka.yuga.raghu.sathwik/viz/Book1_17740665069080/Dashboard1?publish=yes)

### Dashboard Views
- **Sentiment by Company** — Bar chart comparing average sentiment across all 5 companies
- **Sentiment vs Price Change** — Scatter plot revealing correlation between news sentiment and stock movement
- **Company Sentiment Bubbles** — Bubble chart with article volume as size indicator

---

## 🛠 Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core pipeline and data processing |
| VADER | NLP sentiment scoring of headlines |
| NewsAPI | Real-time financial news fetching |
| yFinance | Live stock price and volume data |
| Pandas | Data cleaning and transformation |
| Tableau Public | Interactive dashboard and visualization |

---

## 📁 Project Structure
```
sentiment-dashboard/
├── 1_fetch_news.py         # Fetches headlines via NewsAPI
├── 2_sentiment_stock.py    # Sentiment scoring + stock price merge
├── data/                   # Generated CSVs (gitignored)
├── .env                    # API key storage (gitignored)
└── README.md
```

---

## 🚀 How to Run
```bash
# 1. Clone the repo
git clone https://github.com/sathwiksyr/financial-sentiment-dashboard.git
cd financial-sentiment-dashboard

# 2. Install dependencies
pip install requests pandas vaderSentiment yfinance python-dotenv

# 3. Add your NewsAPI key
# Create a .env file and add:
# NEWSAPI_KEY=your_key_here

# 4. Run the pipeline
python 1_fetch_news.py
python 2_sentiment_stock.py

# 5. Load data/final_dashboard_data.csv into Tableau
```

---

## 💡 Skills Demonstrated

- Data engineering and automated pipeline development
- NLP and AI-driven financial insight generation
- Data cleaning, transformation and validation with Pandas
- API integration — NewsAPI and yFinance
- Interactive dashboard design with Tableau
- Correlation analysis between sentiment and market data

---

## 📈 Results

| Company | Avg Sentiment | Price Change % | Sentiment Label |
|---|---|---|---|
| Amazon | 0.2760 | -0.53% | Positive |
| Apple | 0.0348 | -0.39% | Neutral |
| Tesla | 0.0179 | -3.18% | Neutral |
| Microsoft | -0.0078 | -0.71% | Negative |
| Google | -0.0098 | -0.18% | Negative |

---

