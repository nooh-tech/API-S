import google.generativeai as genai

API_KEY = "AIzaSyBHpARBHIelBn7IE8ZsundGOfpnR6Z5VRE"  # Put your actual API key here

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()

print("Chat with Gemini! Type 'exit' to quit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Goodbye!")
        break
    response = chat.send_message(user_input)
    print("Gemini:", response.text)
