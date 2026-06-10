from chatbot.similarity import (
    load_faqs,
    prepare_faq_vectors,
    find_best_match
)


class FAQChatbot:

    

    def __init__(
        self,
        faq_file,
        threshold=0.30
    ):
        self.faqs = load_faqs(faq_file)
        self.threshold = threshold
        self.vectorizer, self.question_vectors = (
            prepare_faq_vectors(self.faqs)
        )

    def get_response(self, user_question):

        faq, score = find_best_match(
            user_question,
            self.faqs,
            self.vectorizer,
            self.question_vectors
        )

        if score < self.threshold:
            return (
                "Sorry, I couldn't find a relevant answer.",
                score
            )

        return (
            faq["answer"],
            score
        )