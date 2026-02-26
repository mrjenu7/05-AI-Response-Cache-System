# Simple AI response cache simulation

cache = {}

def generate_ai_response(message):
    return f"AI response for: {message}"

def chatbot(message):
    if message in cache:
        print("⚡ Response from cache")
        return cache[message]

    print("🧠 Generating new response")
    response = generate_ai_response(message)
    cache[message] = response

    return response


while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chatbot(user_input)
    print("Bot:", response)