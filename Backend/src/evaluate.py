import os
import sys
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_path = os.path.join(BASE_DIR, "Dataset", "amazon_reviews.csv")

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from preprocess import preprocess_text

data = pd.read_csv(dataset_path)

reviews = data["reviews.text"]
ratings = data["reviews.rating"]

def create_sentiment(rating):

    if rating <= 2:
        return "Negative"

    elif rating == 3:
        return "Neutral"

    else:
        return "Positive"

sentiments = ratings.apply(create_sentiment)

cleaned_reviews = []

for review in reviews:

    cleaned_reviews.append(
        preprocess_text(str(review))
    )

vectorizer = joblib.load(os.path.join(BASE_DIR, "Models", "tfidf.pkl"))

X = vectorizer.transform(cleaned_reviews)

output = sentiments

X_train, X_test, y_train, y_test = train_test_split(
    X,
    output,
    test_size=0.2,
    random_state=42,
    stratify=output
)

model = joblib.load(
    "../models/sentiment_model.pkl"
)

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

precision = precision_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

print("\nMODEL EVALUATION")
print("-------------------------")

print("Accuracy :", accuracy)
print("Precision:", precision)
print("Recall   :", recall)
print("F1 Score :", f1)

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

print("\nConfusion Matrix:")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)
