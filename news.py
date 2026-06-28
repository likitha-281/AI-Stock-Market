import requests
import pandas as pd

# Replace with your own API key
API_KEY = "ec7d3c3011bf4e80b97fddc55cf89e6d"
import pandas as pd

# Replace with your own API key
API_KEY = "ec7d3c3011bf4e80b97fddc55cf89e6d"

url = f"https://newsapi.org/v2/everything?q=TCS&language=en&sortBy=publishedAt&apiKey={API_KEY}"

response = requests.get(url)
news = response.json()

articles = news.get("articles", [])

news_list = []

for article in articles:
    news_list.append({
        "Title": article["title"],
        "Source": article["source"]["name"],
        "Published": article["publishedAt"],
        "Description": article["description"]
    })

df = pd.DataFrame(news_list)

df.to_csv("news.csv", index=False)

print(df.head())

print("\nNews saved successfully!")

url = f"https://newsapi.org/v2/everything?q=TCS&language=en&sortBy=publishedAt&apiKey={API_KEY}"

response = requests.get(url)
news = response.json()

articles = news.get("articles", [])

news_list = []

for article in articles:
    news_list.append({
        "Title": article["title"],
        "Source": article["source"]["name"],
        "Published": article["publishedAt"],
        "Description": article["description"]
    })

df = pd.DataFrame(news_list)

df.to_csv("news.csv", index=False)

print(df.head())

print("\nNews saved successfully!")