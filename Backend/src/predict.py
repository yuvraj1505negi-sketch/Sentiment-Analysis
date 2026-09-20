import joblib

# Load the trained model
model = joblib.load("../models/sentiment_model.pkl")

# Load the TF-IDF vectorizer
tfidf = joblib.load("../models/tfidf.pkl")


def predict_sentiment(review):
    # Convert review into TF-IDF numbers
    review_tfidf = tfidf.transform([review])

    # Predict sentiment
    prediction = model.predict(review_tfidf)

    # Return the prediction
    return prediction[0]