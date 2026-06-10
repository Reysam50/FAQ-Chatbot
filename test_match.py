from chatbot.similarity import (
    load_faqs,
    prepare_faq_vectors,
    find_best_match
)

faqs = load_faqs("data/faq.json")

vectorizer, vectors = prepare_faq_vectors(faqs)

question = "How can I register for classes?"

faq, score = find_best_match(
    question,
    faqs,
    vectorizer,
    vectors
)

print("Question:", question)
print("Matched FAQ:", faq["question"])
print("Answer:", faq["answer"])
print("Score:", score)