import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain how to use the Gemini API in Python."
)

print("Response:")
print(response.text)

# Get Token usage information
usage = response.usage_metadata

print("\nToken Usage:")
print("Input tokens:", usage.prompt_token_count)
print("Output tokens:", usage.candidates_token_count)
print("Total tokens:", usage.total_token_count)

client.close()