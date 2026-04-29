import pandas as pd
import joblib
from preprocessing import clean_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("dataset/reviews.csv")

# Clean text
data["cleaned"] = data["review"].apply(clean_text)

# Vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(data["cleaned"])

# Encode labels
y = data["sentiment"].map({
    "negative": 0,
    "neutral": 1,
    "positive": 2
})

# Train model
model = LogisticRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "sentiment_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("✅ Model trained and saved successfully")
