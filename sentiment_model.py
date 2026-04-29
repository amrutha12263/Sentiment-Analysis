from transformers import pipeline
from langdetect import detect

model = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment"
)

LABELS = {
    "LABEL_0": "Negative",
    "LABEL_1": "Neutral",
    "LABEL_2": "Positive"
}

def analyze(sentences):
    results = model(sentences)
    data = []

    for text, r in zip(sentences, results):
        try:
            lang = detect(text)
        except:
            lang = "unknown"

        data.append({
            "Text": text,
            "Language": lang,
            "Sentiment": LABELS[r["label"]],
            "Confidence": round(r["score"] * 100, 2)
        })
    return data
