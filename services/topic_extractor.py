import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def extract_topics(text):

    prompt = f"""
    Extract all syllabus topics from the following text.

    Return ONLY a JSON array.

    Example:

    [
    "Introduction to Smart Cities",
    "Data Analytics and AI",
    "Smart Transportation",
    "IoT and Sensor Networks"
    ]

    Syllabus:

    {text}
    """

    response = model.generate_content(prompt)

    try:
        cleaned = response.text.replace("```json", "")
        cleaned = cleaned.replace("```", "")
        cleaned = cleaned.strip()

        topics = json.loads(cleaned)

        return topics

    except Exception:

        return [response.text]