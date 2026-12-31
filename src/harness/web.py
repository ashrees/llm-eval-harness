"""A small web server, so people can ask the bot questions from a browser."""

import logging
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from harness import bot

SOURCE_FILE = Path("docs/source.txt")

app = FastAPI()
log = logging.getLogger("uvicorn.error")


class Question(BaseModel):
    text: str



@app.post("/ask")
def ask(question: Question):
    """Send one question to the bot and return its reply."""
    text = question.text.strip()
    if not text:
        return JSONResponse({"error": "Please type a question."}, status_code=400)
    try:
        reply = bot.answer(text, SOURCE_FILE.read_text(encoding="utf-8"))
    except Exception:
        log.exception("The bot could not answer")
        return JSONResponse({"error": "The bot can't answer right now. Please try again in a minute."}, status_code=503)
    return {"reply": reply}
        
