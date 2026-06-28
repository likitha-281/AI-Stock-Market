from transformers import pipeline
import pandas as pd

# Load summarization model
summarizer = pipeline(
    task="summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

# Read news
df = pd.read_csv("news.csv")

# Combine descriptions
text = " ".join(df["Description"].fillna("").tolist())

# Keep input short
text = text[:2500]

summary = summarizer(
    text,
    max_length=120,
    min_length=40,
    do_sample=False
)

print(summary[0]["summary_text"])

with open("summary.txt", "w", encoding="utf-8") as f:
    f.write(summary[0]["summary_text"])

print("summary.txt created successfully")