import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


class GeminiClient:
    """Small wrapper around the Google Gemini API."""

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "GEMINI_API_KEY was not found. "
                "Add it to your .env file."
            )

        self.client = genai.Client(api_key=api_key)
        self.model = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

    def generate(self, prompt, max_output_tokens):
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={
                "max_output_tokens": max_output_tokens,
                "temperature": 0.2,
            },
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text
