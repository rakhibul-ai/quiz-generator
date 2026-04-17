import os
from dotenv import load_dotenv
from google import genai

# ---------------- LOAD API KEY ----------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# ---------------- PROMPTS ----------------

NOTE_PROMPT = """
You are an expert teacher.

Create clean, structured study notes from the given images.

Rules:
- Use headings
- Use bullet points
- Highlight key concepts
- Keep it simple and easy to understand
"""

QUIZ_PROMPT_TEMPLATE = """
You are a quiz generator AI.

Create {level}-level MCQ questions based on the images.

Rules:
- Generate exactly 3 questions
- Each question must have 4 options
- Show correct answers at the end
- Make it educational and clear
"""

# ---------------- FUNCTIONS ----------------

def note_generator(images):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[NOTE_PROMPT] + images
    )

    return response.text


def quiz_generator(level, images):
    prompt = QUIZ_PROMPT_TEMPLATE.format(level=level)

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[prompt] + images
    )

    return response.text