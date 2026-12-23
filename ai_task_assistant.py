import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from typing import Literal

class TaskAnalysis(BaseModel):
    task_title: str
    description: str
    category: Literal["Bug", "Feature", "Improvement"]
    estimated_hours: float
    priority: Literal["Low", "Medium", "High", "Critical"]

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

client = genai.Client(api_key=api_key)

try:
    user_task = input("Enter your development task: ")
    
    if not user_task.strip():
        raise ValueError("Task input cannot be empty.")
    
    prompt = f"""
    Act as a senior software developer and project manager.

    Analyze the following development task:

    {user_task}

    Requirements:
    - Generate a professional task title.
    - Write a clear and detailed description.
    - Classify it as Bug, Feature, or Improvement.
    - Estimate the development effort in hours.
    - Assign priority: Low, Medium, High, or Critical.
    - Do not invent requirements that are not provided.
    - Treat the estimate as an initial estimate, not a guarantee.
    """
    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config = {
            "response_mime_type": "application/json",
            "response_schema": TaskAnalysis,
            "max_output_tokens": 800
        }
    )
    
    task = TaskAnalysis.model_validate_json(response.text)
    
    print("\n========== AI TASK ANALYSIS ==========")
    print("Title:", task.task_title)
    print("Description:", task.description)
    print("Category:", task.category)
    print("Estimated Hours:", task.estimated_hours)
    print("Priority:", task.priority)

    print("\n========== JSON OUTPUT ==========")
    print(task.model_dump_json(indent=4))
    
    usage = response.usage_metadata

    if usage:
        print("\n========== TOKEN USAGE ==========")
        print("Input tokens:", usage.prompt_token_count)
        print("Output tokens:", usage.candidates_token_count)
        print("Total tokens:", usage.total_token_count)
        
except Exception as e:
    print("An error occurred:", str(e))

finally:
    client.close()