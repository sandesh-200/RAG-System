import google.generativeai as genai
from backend.core.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

MODEL_NAME = "models/gemini-flash-latest"

model = genai.GenerativeModel(MODEL_NAME)


def generate_answer(prompt: str) -> str:
    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.2,
                "max_output_tokens": 512,
            }
        )

        return response.text.strip()

    except Exception as e:
        # IMPORTANT: prevent backend crash
        return "I couldn't generate an answer due to a model error."
