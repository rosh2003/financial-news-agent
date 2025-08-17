import os
from typing import Any

import requests
import streamlit as st
from dotenv import load_dotenv


def fetch_news(query, api_key, page_size=5):
    url = "https://newsapi.org/v2/everything"
    params: dict[str, Any | str | int] = {
        "q": query,
        "sortBy": "popularity", #publishedAt
        "language": "en",
        "pageSize": page_size,
        "apiKey": api_key
  #     'from=2025-08-16&'

    }
    response = requests.get(url, params=params)
    data = response.json()
    return data["articles"]


load_dotenv()
news_api = os.getenv("NEWS_API") 

st.set_page_config(page_title="Financial News Tool", page_icon=":newspaper:", layout="wide")


st.title("Financial News Tool 📰💹")

# Input: ticker or keyword
query = st.text_input("Enter a stock ticker, company name or keyword:")

if st.button("Get News"):
    if query:
        st.write(f"Fetching news for: {query}")
        # Here you would call your function to fetch and display the news
        # For example: news = fetch_news(query)
        # st.write(news)
        # url = ('https://newsapi.org/v2/everything?'
        #     f'q={query}&'
        #     'from=2025-08-16&'
        #     'sortBy=popularity&'
        #     f'{news_api}')
        # response = requests.get(url)
        # print(response.json)
        # print(response.status_code)
        # print(response)
        data = fetch_news(query, news_api)
        print(data)
        
    else:
        st.error("Please enter a valid ticker, company name or keyword.")