"""The bot under test. This is the only file that knows which LLM provider we use."""

import os
from pathlib import Path


from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL="gemini-3.5-flash-lite"
PROMPT_FILE = Path("prompts/system_prompt.md")
MAX_TOKENS = 500


def build_prompt(source_text: str) -> str:
    """Put the agreement text into the system prompt."""
    template = PROMPT_FILE.read_text(encoding="utf-8")
    if "{document}" not in template:
        raise ValueError(f"Np {{document}} slot in {PROMPT_FILE}")
    return template.replace("{document}", source_text)


def answer(question: str, source_text: str) -> str:
    """Ask the model one question about the agreement and return its reply."""
    load_dotenv()
    client = genai.Client(api_key=os.environ["LLM_API_KEY"])
    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=build_prompt(source_text),
            temperature=0,
            max_output_tokens=MAX_TOKENS,
        ),
    )
    if not response.text:
        raise RuntimeError("The model returned an empty reply")
    return response.text
