#project config

import google.generativeai as genai
genai.configure(api_key="AIzaSyBBA9jVaVXR-tlpRXVFFpab5YQjwTp93ZE")
apple=genai.GenerativeModel("gemini-2.5-flash")
chat=apple.start_chat(history=[])
print("hi!! I'm apple the chat-bot")
while True:
    user_input=input("user:")
    if user_input.lower()=="bye":
        break
    response=chat.send_message(user_input)
    print("apple: ",response.text)
