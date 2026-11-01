
import joblib
from pathlib import Path

# Get the current folder location
folder = Path(__file__).resolve().parent

print("\n================================")
print("   SENTIMENT MODEL VERIFICATION")
print("================================")

# Load Sentiment Model
print("\nLoading sentiment model...")

model = joblib.load(folder / "sentiment_model.pkl")

print("Sentiment model loaded successfully!")

# Load TF-IDF Vectorizer
print("\nLoading TF-IDF vectorizer...")

tfidf = joblib.load(folder / "tfidf.pkl")

print("TF-IDF vectorizer loaded successfully!")

# Display Model Information
print("\n========== MODEL INFORMATION ==========")

print("Model Type:", type(model))

# Display TF-IDF Information
print("\n========== TF-IDF INFORMATION ==========")

print("Vectorizer Type:", type(tfidf))
print("Vocabulary Size:", len(tfidf.vocabulary_))

# Display Sentiment Classes
print("\n========== SENTIMENT CLASSES ==========")

print("Classes:", model.classes_)

# Final Result
print("\n================================")
print("SUCCESS: BOTH PKL FILES LOADED!")
print("================================")
