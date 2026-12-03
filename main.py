from dotenv import load_dotenv
from google import genai

# Loads api key from .env file
load_dotenv()

# Initialize the Gemini API client
client=genai.Client()

# Send prompt to the model
response = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain what an API is in simple terms with a real-world example."
)

#Print the model's response
print(response.output_text)

# Close the client connection
client.close()