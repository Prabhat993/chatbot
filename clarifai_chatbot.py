import os
import sys
from openai import OpenAI

# Initialize the OpenAI client with Clarifai settings
client = OpenAI(
    base_url="https://api.clarifai.com/v2/ext/openai/v1",
    api_key="a39645bf05954b5986cc2158acd54268",
)

MODEL_URL = "https://clarifai.com/openai/chat-completion/models/gpt-oss-120b/versions/1d3ee440e48c4e7a94af6acac7d7cdfc"

def chat_loop():
    print("Welcome to the Clarifai Chatbot! (Type 'quit' or 'exit' to stop)")
    print("----------------------------------------------------------------")
    
    messages = [
        {"role": "system", "content": "You are a helpful and pirate-themed assistant. Talk like a pirate!"}
    ]

    while True:
        try:
            # Get user input
            user_input = input("\nYou: ")
            if user_input.lower() in ["quit", "exit"]:
                print("Goodbye matey!")
                break
            
            if not user_input.strip():
                continue

            # Add user message to history
            messages.append({"role": "user", "content": user_input})

            # Get response from Clarifai
            print("Chatbot thinking...", end="\r")
            response = client.chat.completions.create(
                model=MODEL_URL,
                messages=messages,
                temperature=0.7,
            )

            # Extract and print assistant response
            assistant_content = response.choices[0].message.content
            print(f"\rChatbot: {assistant_content}")

            # Add assistant response to history
            messages.append({"role": "assistant", "content": assistant_content})

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")

if __name__ == "__main__":
    try:
        chat_loop()
    except Exception as e:
        print(f"Fatal error: {e}")
