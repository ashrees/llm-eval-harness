"""Save bot replies to disk, so running the same test again is free."""


import hashlib
import json
from pathlib import Path

CACHE_DIR = Path("cache")


def cache_path(model: str, prompt: str, question: str) -> Path:
    """Same model, prompt and question give the same file name. Any change gives a new one."""
    key =json.dumps([model, prompt, question])
    return CACHE_DIR / (hashlib.sha256(key.encode("utf-8")).hexdigest() + ".txt")
