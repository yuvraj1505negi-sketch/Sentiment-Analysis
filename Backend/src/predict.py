import joblib

model = joblib.load("../Models/sentiment_model.pkl")

tfidf = joblib.load("../Models/tfidf.pkl")

def predict_sentiment(review):

    review_tfidf = tfidf.transform([review])

    prediction = model.predict(review_tfidf)

    return prediction[0]