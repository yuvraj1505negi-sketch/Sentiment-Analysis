from sklearn.feature_extraction.text import TfidfVectorizer

def create_tfidf():

    vectorizer = TfidfVectorizer(
        max_features=5000
    )

    return vectorizer
