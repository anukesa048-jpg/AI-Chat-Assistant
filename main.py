from chatbot import get_response

print("================================")
print("     AI CHAT ASSISTANT")
print("================================")
print("Hello! Welcome to AI Chat Assistant.")
print("Type 'exit' to close the chatbot.")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye! Have a nice day!")
        break

    response = get_response(user_input)
    print("Bot:", response)