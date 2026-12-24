import joblib
from pathlib import Path

# Get the Backend directory path
BASE_DIR = Path(__file__).resolve().parents[1]

# Load the trained sentiment analysis model
model = joblib.load(BASE_DIR / "Models" / "sentiment_model.pkl")

# Load the TF-IDF vectorizer
tfidf = joblib.load(BASE_DIR / "Models" / "tfidf.pkl")


def predict_sentiment(review):
    review_tfidf = tfidf.transform([review])

    prediction = model.predict(review_tfidf)

    return prediction[0]