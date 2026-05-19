import os
from google import genai
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found.")
    exit()

client = genai.Client(api_key=api_key)

chat = client.chats.create(model="gemini-2.5-flash")

print("Enter prompts below! Type 'x' to quit the session.")
print("=" * 50)

while True:
    user_input = input("Enter prompt: ")

    if user_input.strip() == None:
        print("Please try again with valid input.")
        continue
    
    if user_input.lower() == "x":
        print("\nThank you, goodbye!")
        break
    
    try:
        response = chat.send_message(user_input)
        print("Response:", response.text)
        print()
    except Exception as e:
        print(f"An error was encountered : {e}")
        print()








