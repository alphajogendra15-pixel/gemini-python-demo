import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

prompt = """
Explain how REST APIs work.
Give a real-world example using an
e-commerce application.
"""

print("Gemini is generating a response:\n")

# Start streaming
for chunk in client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",
    contents=prompt
):
    if chunk.text:
        print(chunk.text, end="", flush=True)

print("\n\nStreaming complete.")

client.close()