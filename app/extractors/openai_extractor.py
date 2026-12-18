
import json
from openai import OpenAI
from app.config.settings import settings


class OpenAIExtractor:
    """Extract structured JSON data from unstructured text."""

    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is missing. Add it to your .env file."
            )

        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL

    def extract(self, raw_text: str) -> dict:
        if not raw_text or not raw_text.strip():
            raise ValueError("Input text cannot be empty.")

        prompt = f"""
You are a data extraction assistant.

Extract the important information from the text below.
Return only valid JSON.
Do not invent missing information. Use null for missing values.

TEXT:
{raw_text}
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You extract information accurately and return valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"},
            temperature=0
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError("OpenAI returned an empty response.")

        try:
            return json.loads(content)
        except json.JSONDecodeError as error:
            raise ValueError("OpenAI returned invalid JSON.") from error
