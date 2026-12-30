import pytest
from google.genai import errors

from harness import bot


def fake_model(monkeypatch, *results):
    """Replace the model with one that gives these results in order. Returns the waits."""
    results = list(results)
    waits = []


    def ask(message, prompt):
        result = results.pop(0)
        if isinstance(result, Exception):
            raise result
        return result

    monkeypatch.setattr(bot, "ask_model", ask)
    monkeypatch.setattr(bot.time, "sleep", waits.append)
    return waits


BUSY = errors.APIError(429, {})
BAD_KEY = errors.APIError(400, {})


def test_waits_and_tries_again_when_busy(monkeypatch):
    waits = fake_model(monkeypatch, BUSY, BUSY, "real reply")
    assert bot.ask_with_retry("message", "prompt") == "real reply"
    assert waits == [15, 30]


def test_does_not_retry_a_bad_request(monkeypatch):
    waits = fake_model(monkeypatch, BAD_KEY)
    with pytest.raises(errors.APIError):
        bot.ask_with_retry("message", "prompt")
    assert waits == []


def test_gives_up_after_the_last_wait(monkeypatch):
    waits = fake_model(monkeypatch, BUSY, BUSY, BUSY, BUSY)
    with pytest.raises(errors.APIError):
        bot.ask_with_retry("message", "prompt")
    assert waits == [15, 30, 60]
