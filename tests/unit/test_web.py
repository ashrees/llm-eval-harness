from fastapi.testclient import TestClient

from harness import bot
from harness.web import app

client = TestClient(app)

def test_a_question_gets_the_bots_reply(monkeypatch):
    monkeypatch.setattr(bot, "answer", lambda question, source: "a fake reply")
    response = client.post("/ask", json={"text": "Do I pay interest?"})
    assert response.status_code == 200
    assert response.json() == {"reply": "a fake reply"}


def test_an_empty_question_never_reaches_the_bot(monkeypatch):
    calls = []
    monkeypatch.setattr(bot, "answer", lambda question, source: calls.append(question))
    response = client.post("/ask", json={"text": "   "})
    assert response.status_code == 400
    assert calls == []


def test_a_bot_error_is_hidden_from_the_user(monkeypatch):
    def broken(question, source):
        raise RuntimeError("secret details")

    monkeypatch.setattr(bot, "answer", broken)
    response = client.post("/ask", json={"text": "unlimited"})
    assert response.status_code == 503
    assert "secret details" not in response.text
