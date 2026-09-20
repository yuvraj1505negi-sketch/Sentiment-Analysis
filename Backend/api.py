
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from pydantic import BaseModel

from src.predict import predict_sentiment

app = FastAPI()

class Review(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Sentiment Analysis API is running"}

@app.post("/predict")
def predict(review: Review):

    result = predict_sentiment(review.text)

    return {
        "review": review.text,
        "sentiment": result
    }