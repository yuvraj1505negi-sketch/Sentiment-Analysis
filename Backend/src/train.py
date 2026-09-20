import os
import sys
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from preprocess import preprocess_text
from feature_extraction import create_tfidf

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_path = os.path.join(BASE_DIR, "Dataset", "amazon_reviews.csv")

data = pd.read_csv(dataset_path)
print("Dataset loaded successfully!")
print(data.columns.tolist())
print("Number of reviews:", len(data))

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

print("Cleaning reviews...")

cleaned_reviews = []

for review in reviews:

    cleaned_review = preprocess_text(str(review))

    cleaned_reviews.append(cleaned_review)

print("Creating TF-IDF features...")

vectorizer = create_tfidf()

X = vectorizer.fit_transform(cleaned_reviews)

output = sentiments

X_train, X_test, y_train, y_test = train_test_split(
    X,
    output,
    test_size=0.2,
    random_state=42,
    stratify=output
)

models = {

    "Logistic Regression":
        LogisticRegression(max_iter=1000),

    "Naive Bayes":
        MultinomialNB(),

    "SVM":
        LinearSVC(),

    "Random Forest":
        RandomForestClassifier(
            n_estimators=100,
            random_state=42
        ),

    "Decision Tree":
        DecisionTreeClassifier(
            random_state=42
        ),

    "KNN":
        KNeighborsClassifier(
            n_neighbors=5
        )
}

results = {}

for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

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

    results[name] = {
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    }

    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)

print("\size-----------------------------")
print("MODEL COMPARISON")
print("-----------------------------")

for name, scores in results.items():

    print("\size", name)

    print("Accuracy :", scores["Accuracy"])
    print("Precision:", scores["Precision"])
    print("Recall   :", scores["Recall"])
    print("F1 Score :", scores["F1 Score"])

best_model_name = max(
    results,
    key=lambda model: results[model]["F1 Score"]
)

best_model = models[best_model_name]

print("\nBest model:", best_model_name)

os.makedirs("../models", exist_ok=True)

joblib.dump(vectorizer, os.path.join(BASE_DIR, "Models", "tfidf.pkl"))

joblib.dump(model, os.path.join(BASE_DIR, "Models", "sentiment_model.pkl"))

print("\nModel saved successfully!")
print("TF-IDF vectorizer saved successfully!")