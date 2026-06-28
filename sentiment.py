import pandas as pd
from transformers import pipeline

# Load sentiment model
classifier = pipeline("sentiment-analysis")

# Read news
df = pd.read_csv("news.csv")

# Analyze sentiment
df["Sentiment"] = df["Title"].apply(
    lambda x: classifier(str(x))[0]["label"]
)

# Save results
df.to_csv("news_sentiment.csv", index=False)

print(df[["Title", "Sentiment"]].head())

print("\nSentiment analysis completed!")