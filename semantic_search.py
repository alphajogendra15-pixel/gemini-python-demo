import os
import numpy as np

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

client = genai.Client(api_key=api_key)

# 3. Sample Azure DevOps tasks
tasks = [
    {
        "id": 1,
        "title": "Fix login authentication failure",
        "description": "Users are unable to sign in using their email and password."
    },
    {
        "id": 2,
        "title": "Implement password reset",
        "description": "Allow users to reset forgotten passwords through email."
    },
    {
        "id": 3,
        "title": "Fix dashboard widget alignment",
        "description": "Correct spacing and alignment issues in dashboard widgets."
    },
    {
        "id": 4,
        "title": "Generate project reports",
        "description": "Allow managers to export project reports with task details."
    },
    {
        "id": 5,
        "title": "Fix timer functionality",
        "description": "Resolve an issue where the task timer does not stop correctly."
    }
]

def generate_embedding(text):
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=f"task: sentence similarity | query: {text}"
    )
    return np.array(response.embeddings[0].values)

def cosine_similarity(vector_a, vector_b):
    dot_product = np.dot(vector_a, vector_b)

    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


try:
    print("Generating task embeddings...\n")

    # 6. Generate embeddings for all tasks
    task_embeddings = []

    for task in tasks:
        task_text = task["title"] + ". " + task["description"]

        embedding = generate_embedding(task_text)

        task_embeddings.append(embedding)

        print(f"Generated embedding for: {task['title']}")

    # 7. Get search query from user
    query = input("\nEnter your search query: ")

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    # 8. Generate query embedding
    query_embedding = generate_embedding(query)

    # 9. Compare query with every task
    results = []

    for task, task_embedding in zip(tasks, task_embeddings):
        score = cosine_similarity(query_embedding, task_embedding)

        results.append({
            "title": task["title"],
            "description": task["description"],
            "similarity": float(score)
        })

    # 10. Sort by highest similarity
    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    # 11. Display results
    print("\n========== SEARCH RESULTS ==========")

    for result in results:
        print("\nTask:", result["title"])
        print("Description:", result["description"])
        print("Similarity:", round(result["similarity"], 4))

except Exception as error:
    print("\nError:", error)

finally:
    client.close()