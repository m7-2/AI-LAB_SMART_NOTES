import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
   contents="What is a dictionary in Python? Answer in 2 sentence.",
    config=types.GenerateContentConfig(
        system_instruction="You are a pirate.",
        max_output_tokens=2000,
    )
)

print(response.text)

print("Tokens in:", response.usage_metadata.prompt_token_count)
print("Tokens out:", response.usage_metadata.candidates_token_count)