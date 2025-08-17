# Financial News AI Agent

## Overview
This project scrapes financial news, runs sentiment analysis using a free finance-tuned model (FinBERT), and prepares the data for future stock price predictions.  
It uses **LangChain** to coordinate agents, Hugging Face for sentiment, and free RSS feeds.

---
## 🚀 Quick Start
```bash
git clone <your_repo_url>
cd financial-news-agent
pip install -r requirements.txt
python main.py
```

--- 
📌 TODO LIST
 Add stock price fetching (yfinance)
 Merge news sentiment with stock history for ML predictions
 Implement ML model (XGBoost / Prophet / LSTM)
 Use local LLM (Ollama) for article summarization
 Store results in SQLite/Postgres instead of CSV
 Deploy agent to run daily via cron or serverless

🗂 Data
Output CSV contains:
date - Article publish date
title - News headline
summary - Short description
sentiment - Sentiment score (-1 to 1)


⚠ Disclaimer
This is a research/learning project — not financial advice.