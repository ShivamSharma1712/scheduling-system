import os
import requests
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")
T5_API_URL = os.getenv("T5_API_URL")

headers = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}


def summarize_text(text):

    text = text[:2000]

    prompt = f"""
    Summarize the following syllabus:

    {text}
    """

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 150,
            "temperature": 0.3
        }
    }

    response = requests.post(
        T5_API_URL,
        headers=headers,
        json=payload
    )

    return response.json()