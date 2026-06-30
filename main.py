# ---------------------------------------------------------
# Import required libraries
# ---------------------------------------------------------
from dotenv import load_dotenv
import os
import json
from groq import Groq

# ---------------------------------------------------------
# Load API key from .env
# ---------------------------------------------------------
load_dotenv()

# ---------------------------------------------------------
# Create Groq client
# ---------------------------------------------------------
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ---------------------------------------------------------
# File that stores conversation history permanently
# ---------------------------------------------------------
MEMORY_FILE = "conversation.json"

# ---------------------------------------------------------
# Load previous conversation if it exists
# ---------------------------------------------------------
if os.path.exists(MEMORY_FILE):

    with open(MEMORY_FILE, "r") as file:
        messages = json.load(file)

else:
    messages = []

print("🤖 AI Chatbot")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Save user's message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Send entire conversation
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    assistant_reply = response.choices[0].message.content

    print("\nAssistant:")
    print(assistant_reply)
    print()

    # Save assistant's reply
    messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    # -----------------------------------------------------
    # Save updated conversation into the JSON file
    # -----------------------------------------------------
    with open(MEMORY_FILE, "w") as file:
        json.dump(messages, file, indent=4)