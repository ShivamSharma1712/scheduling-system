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


def generate_schedule(syllabus_text, instruction):

    prompt = f"""
You are an intelligent study planner.

SYLLABUS:

{syllabus_text}

USER REQUEST:

{instruction}

Tasks:

1. Understand which units the user wants.
2. Extract only topics from those units.
3. Create a balanced study schedule.
4. If user says "morning", use 9 AM - 12 PM.
5. If user says "afternoon", use 2 PM - 5 PM.
6. If user says "evening", use 5 PM - 8 PM.
7. Divide topics evenly across days.
8. Mention actual topic names.
9. Return ONLY valid JSON.

Example:

[
  {{
    "date": "2026-06-01",
    "time": "2 PM - 3 PM",
    "topic": "IoT Fundamentals"
  }},
  {{
    "date": "2026-06-01",
    "time": "3 PM - 4 PM",
    "topic": "Smart Sensors"
  }}
]

Return JSON only.
"""

    response = model.generate_content(prompt)

    try:

        cleaned = response.text
        cleaned = cleaned.replace("```json", "")
        cleaned = cleaned.replace("```", "")
        cleaned = cleaned.strip()

        return json.loads(cleaned)

    except Exception:

        return {
            "raw_response": response.text
        }