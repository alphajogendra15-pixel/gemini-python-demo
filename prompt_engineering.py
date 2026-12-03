from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

prompt = """
Act as a senior backend developer.

Context:
I'm building an Azure DevOps Time Tracker
using Node.js, Express.js, and PostgreSQL.

Task:
Design an API endpoint to record working hours.

Constraints:
- Follow REST API conventions.
- Validate the input.
- Include proper error handling.

Output format:
1. HTTP method and endpoint
2. Request body
3. Success response
4. Error responses
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print(response.text)

client.close()