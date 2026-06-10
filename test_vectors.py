from chatbot.similarity import (
    load_faqs,
    prepare_faq_vectors
)

faqs = load_faqs("data/faq.json")

vectorizer, vectors = prepare_faq_vectors(faqs)

print("Number of FAQs:", len(faqs))
print("Vector shape:", vectors.shape)