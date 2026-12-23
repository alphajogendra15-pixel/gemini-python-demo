import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

client = genai.Client(api_key=api_key)

try:
    text="How do I reset my password?"
    
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text,
    )
    
    embedding = response.embeddings[0].values
    
    print("Original text:", text)
    print("\nEmbedding dimensions:", len(embedding))
    print("\nFirst 10 vector values:")
    
    # Print the first 10 values of the embedding vector
    print(embedding[:10])

except Exception as e:
    print("An error occurred:", str(e))
    
finally:
    client.close()