import json
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

from chatbot.preprocessing import preprocess_text


def load_faqs(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def prepare_faq_vectors(faqs):
    """
    Convert FAQ questions into TF-IDF vectors.
    """

    questions = [
        preprocess_text(faq["question"])
        for faq in faqs
    ]

    vectorizer = TfidfVectorizer()

    question_vectors = vectorizer.fit_transform(questions)

    return vectorizer, question_vectors

def find_best_match(
    user_question,
    faqs,
    vectorizer,
    question_vectors
):
    """
    Find the FAQ most similar to the user's question.
    """

    cleaned_question = preprocess_text(user_question)

    user_vector = vectorizer.transform(
        [cleaned_question]
    )

    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match_index = similarities.argmax()

    best_score = similarities[0][best_match_index]

    return (
        faqs[best_match_index],
        best_score
    )