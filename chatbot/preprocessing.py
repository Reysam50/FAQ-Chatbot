import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Load English stopwords once when the module starts
STOP_WORDS = set(stopwords.words("english"))


def preprocess_text(text):
    """
    Clean and tokenize text for NLP processing.
    """

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Tokenize
    tokens = word_tokenize(text)

    # Remove stop words
    filtered_tokens = [
        word
        for word in tokens
        if word not in STOP_WORDS
    ]

    # Join back into a cleaned sentence
    return " ".join(filtered_tokens)