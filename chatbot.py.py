def bot():
    print("Welcome to My Chatbot")
    while True:
        msg = input("You: ").lower()
        if msg == "hi":
            print("Bot: Hello!")
        elif msg == "hello":
            print("Bot: Hi, nice to meet you!")
        elif msg == "how are you":
            print("Bot: I am doing great!")
        elif msg == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Please ask another question.")
bot()