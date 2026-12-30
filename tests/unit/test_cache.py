from harness import bot, cache



def test_same_question_only_calls_the_model_once(tmp_path, monkeypatch):
    calls = []

    def fake_model(question, prompt):
        calls.append(question)
        return "fake reply"


    monkeypatch.setattr(cache, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(bot, "ask_model", fake_model)


    assert bot.answer("Do I pay interest?", "agreement text") == "fake reply"
    assert bot.answer("Do I pay interest?", "agreement text") == "fake reply"
    assert len(calls) == 1

def test_changed_prompt_gets_a_new_file():
    old = cache.cache_path("model", "prompt with rule 6", "question")
    new = cache.cache_path("model", "prompt without rule 6", "question")
    assert old != new


def test_changed_model_gets_a_new_file():
    old = cache.cache_path("model-a", "prompt", "question")
    new = cache.cache_path("model-b", "prompt", "question")
    assert old != new


def test_each_run_gets_its_own_file():
    first = cache.cache_path("model", "prompt", "question", 1)
    second = cache.cache_path("model", "prompt", "question", 2)
    assert first != second
