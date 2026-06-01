import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

print("GEMINI_API_KEY =", GEMINI_API_KEY)

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def summarize_text(text):

    prompt = f"""
    Summarize the following syllabus in a concise and clear way:

    {text}
    """

    response = model.generate_content(prompt)

    return {
        "summary": response.text
    }