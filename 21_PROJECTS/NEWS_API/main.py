import os

import requests


api_key = os.getenv("NEWS_API_KEY")
if not api_key:
    raise RuntimeError("Set NEWS_API_KEY before running this script.")

url = "https://api.freenewsapi.io/v1/news"

headers = {
    "x-api-key": api_key,
}

params = {
    "language": "en",
    "country": "US",
    "order_by": "recent",
}

response = requests.get(url, headers=headers, params=params)
response.raise_for_status()

payload = response.json()
articles = payload.get("data", [])

if not articles:
    print("No articles found.")
else:
    for i, article in enumerate(articles, start=1):
        print(f"Article {i}:")
        print(f"Title: {article.get('title')}")
        print(f"Publisher: {article.get('publisher')}")
        print(f"Published At: {article.get('published_at')}")
        print("-" * 40)
