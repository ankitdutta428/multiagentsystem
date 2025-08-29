import requests
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("API key not found.")
def run_reasoning_agent(question, answer_html):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"}
    payload = {
        "model": "microsoft/phi-3-mini-128k-instruct",
        "messages": [
            {"role": "system", "content": "You're a helpful science assistant."},
            {"role": "user", "content": f"Based on the following answer, summarize and analyze it:\n\n{answer_html}\n\nQuestion: {question}"}
        ]
    }

    print("Using API key:", API_KEY[:10], "...")  # only print first 10 chars for safety
    res = requests.post(url, headers=headers, json=payload)
    response = res.json()
    print("LLM API raw response:", response)  


    if "choices" not in response:
        print("❌ LLM API returned an error:", response)
        return None

    return response["choices"][0]["message"]["content"]

