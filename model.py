import joblib
from preprocessing import clean_text

model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def predict_sentiment(text):
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])
    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector).max()

    sentiment_map = {
        0: ("Negative", "😞"),
        1: ("Neutral", "😐"),
        2: ("Positive", "😊")
    }

    sentiment, emoji_icon = sentiment_map[prediction]
    confidence = round(probability * 100, 2)

    return sentiment, confidence, emoji_icon, cleaned
