from chatbot.chatbot import FAQChatbot

bot = FAQChatbot("data/faq.json")

print("FAQ Chatbot Started")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    answer, score = bot.get_response(user_input)

    print(f"Bot: {answer}")
    print(f"(Similarity Score: {score:.2f})\n")