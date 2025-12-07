def chatbot_reply(message: str) -> str:
    message = message.lower()

    responses = {
        "hello": "Hi! How can I help you?",
        "how are you": "I'm just a program, but thanks for asking!",
        "what is your name": "I am a simple chatbot created to assist you.",
        "bye": "Goodbye! Have a nice day!"
    }

    return responses.get(message, "I'm sorry, I don't understand that message.")


def main():
    repeat = 1
    while repeat != 0:
        user_input = input("Type your message: ")

        reply = chatbot_reply(user_input)
        print(reply)

        if user_input.lower() == "bye":
            repeat = 0
if __name__ == "__main__":
    main()