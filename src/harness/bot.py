"""The bot under test. This is the only file that knows which LLM provider we use."""

import os
from pathlib import Path
from harness.cache import cache_path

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
        raise ValueError(f"No {{document}} slot in {PROMPT_FILE}")
    return template.replace("{document}", source_text)


def ask_model(question: str, prompt: str) -> str:
    """Saend one question to the model. This costs a real API call."""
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


def answer(question: str, source_text: str) -> str:
    """Return the saved reply if there is one. Otherwise ask the model and save it."""
    prompt = build_prompt(source_text)
    path = cache_path(MODEL, prompt, question)
    if path.exists():
        return path.read_text(encoding="utf-8")
    reply = ask_model(question, prompt)
    path.parent.mkdir(exist_ok=True)
    path.write_text(reply, encoding="utf-8")
    return reply
