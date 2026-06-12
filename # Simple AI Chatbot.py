# Simple AI Chatbot

print("=== AI Chatbot ===")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I am fine. Thank you for asking!")

    elif user_input == "what is your name":
        print("Bot: I am a simple AI Chatbot.")

    elif user_input == "who created you":
        print("Bot: I was created using Python programming.")

    elif user_input == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user_input == "what is python":
        print("Bot: Python is a popular programming language.")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that question.")