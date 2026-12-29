from unittest.mock import patch

from harness import bot

def test_ask_model_sends_the_prompt_and_question(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "fake-key")
    with patch.object(bot.genai, "Client") as fake_client:
        call = fake_client.return_value.models.generate_content
        call.return_value.text = "fake reply"


        assert bot.ask_model("my question", "my prompt") == "fake reply"

    sent = call.call_args.kwargs
    assert sent["contents"] == "my question"
    assert sent["config"].system_instruction == "my prompt"
