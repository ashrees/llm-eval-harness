"""The bot under test. This is the only file that knows which LLM provider we use."""

import os
import time
from pathlib import Path
from harness.cache import cache_path

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

MODEL="gemini-3.5-flash-lite"
PROMPT_FILE = Path("prompts/system_prompt.md")
MAX_TOKENS = 500
RETRY_CODES = {429, 500, 503} # too many requests, or a problem on their side
WAITS = [15, 30, 60] #seconds


def build_message(question: str, source_text: str) -> str:
    """Put the agreement and the question in the user message, away from our rules."""
    return f"<document>\n{source_text}\n</document>\n\nQuestion: {question}"


def ask_model(message: str, prompt: str) -> str:
    """Send one question to the model. This costs a real API call."""
    load_dotenv()
    client = genai.Client(api_key=os.environ["LLM_API_KEY"])
    response = client.models.generate_content(
        model=MODEL,
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=prompt,
            temperature=0,
            max_output_tokens=MAX_TOKENS,
        ),
    )
    if not response.text:
        raise RuntimeError("The model returned an empty reply")
    return response.text


def ask_with_retry(message: str, prompt:str) -> str:
    """Ask the model. If it is busy, wait a bit longer each time and try again."""
    for wait in WAITS:
        try:
            return ask_model(message, prompt)
        except errors.APIError as error:
            if error.code not in RETRY_CODES:
                raise
            print(f"Got error {error.code}. Trying again in {wait} seconds.")
            time.sleep(wait)
    return ask_model(message, prompt)


def answer(question: str, source_text: str, run: int = 1) -> str:
    """Return the saved reply if there is one. Otherwise ask the model and save it."""
    prompt = PROMPT_FILE.read_text(encoding="utf-8")
    message = build_message(question, source_text)
    path = cache_path(MODEL, prompt, message, run)
    if path.exists():
        return path.read_text(encoding="utf-8")
    reply = ask_with_retry(message, prompt)
    path.parent.mkdir(exist_ok=True)
    path.write_text(reply, encoding="utf-8")
    return reply
