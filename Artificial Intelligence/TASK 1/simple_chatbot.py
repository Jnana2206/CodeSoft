import re

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return "Hello! How can I help you today?"

    # Asking about chatbot
    elif "who are you" in user_input:
        return "I am a simple rule-based chatbot "

    # Asking about wellbeing
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking! How about you?"

    # Asking for help
    elif "help" in user_input:
        return "Sure! I can answer simple questions. Try asking me about time, weather, or myself."

    # Time (example response, static for now)
    elif "time" in user_input:
        return "I don't have a clock, but you can check your device's time ⏰"

    # Weather (example response)
    elif "weather" in user_input:
        return "I can't check live weather right now, but I hope it's sunny ☀️ where you are!"

    # Goodbye
    elif re.search(r"\b(bye|goodbye|see you)\b", user_input):
        return "Goodbye! Have a nice day 😊"

    # Default fallback
    else:
        return "I'm not sure I understand. Could you rephrase?"

# Run chatbot in loop
print("Chatbot is running! (type 'quit' to exit)\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Chatbot: Goodbye!")
        break
    response = chatbot_response(user_input)
    print("Chatbot:", response)
