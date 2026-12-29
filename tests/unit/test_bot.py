from unittest.mock import patch

from harness import bot, cache

def test_ask_model_sends_the_prompt_and_question(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "fake-key")
    with patch.object(bot.genai, "Client") as fake_client:
        call = fake_client.return_value.models.generate_content
        call.return_value.text = "fake reply"


        assert bot.ask_model("my question", "my prompt") == "fake reply"

    sent = call.call_args.kwargs
    assert sent["contents"] == "my question"
    assert sent["config"].system_instruction == "my prompt"


def test_document_is_sent_as_material_not_as_rules(tmp_path, monkeypatch):
    sent = {}


    def fake_model(message, prompt):
        sent["message"] = message
        sent["prompt"] = prompt
        return "fake reply"

    monkeypatch.setattr(cache, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(bot, "ask_model", fake_model)
    bot.answer("my question", "AGREEMENT TEXT")

    assert "AGREEMENT TEXT" in sent["message"]
    assert "my question" in sent["message"]
    assert "AGREEMENT TEXT" not in sent["prompt"]
