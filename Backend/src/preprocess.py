# Import required libraries
import re
import nltk

# Download required NLTK data (only needed the first time)
nltk.download("stopwords")
nltk.download("wordnet")

# Import stopwords and lemmatizer
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Store English stopwords
stop_words = stopwords.words("english")

# Create lemmatizer object
lemmatizer = WordNetLemmatizer()


# Function to clean review text
def preprocess_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and numbers
    text = re.sub("[^a-zA-Z ]", "", text)

    # Split sentence into words
    words = text.split()

    # Create an empty list
    cleaned_words = []

    # Check every word
    for word in words:

        # Remove stopwords
        if word not in stop_words:

            # Convert word to its base form
            word = lemmatizer.lemmatize(word)

            # Add to cleaned list
            cleaned_words.append(word)

    # Join words into a sentence
    cleaned_text = " ".join(cleaned_words)

    return cleaned_text
