import os
import json

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Define expected output structure using
class TaskEstimate(BaseModel):
    task_title: str
    description: str
    category: str
    estimated_hours: float

prompt = """
Analyze this development task:

"Implement user login functionality
using Next.js and Node.js.

Include email/password authentication,
input validation, and error handling."

Generate a suitable task description
and estimate the development effort.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_schema": TaskEstimate
    }
)

# Convert json response to a python object
task = TaskEstimate.model_validate_json(response.text)

print("Task Title:", task.task_title)
print("Description:", task.description)
print("Category:", task.category)
print("Estimated Hours:", task.estimated_hours)

client.close()