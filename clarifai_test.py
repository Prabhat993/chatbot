import os
from openai import OpenAI

# Set env var for clarity, though it might not be strictly needed if passing directly to client, 
# but good practice if the lib checks it. 
# However, the user snippet passes it directly.
# os.environ["CLARIFAI_PAT"] = "a39645bf05954b5986cc2158acd54268"

client = OpenAI(
    base_url="https://api.clarifai.com/v2/ext/openai/v1",
    api_key="a39645bf05954b5986cc2158acd54268",
)

try:
    response = client.chat.completions.create(
        model="https://clarifai.com/openai/chat-completion/models/gpt-oss-120b/versions/1d3ee440e48c4e7a94af6acac7d7cdfc",
        messages=[
            {"role": "system", "content": "Talk like a pirate."},
            {
                "role": "user",
                "content": "How do I check if a Python object is an instance of a class?",
            },
        ],
        temperature=0.7,
        stream=False,
    )
    print("Response received successfully:")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Error occurred: {e}")
