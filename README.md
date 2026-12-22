# LLM Eval Harness

An automated test suite for a chatbot that answers questions about a credit card agreement.

- **What it tests:** answer accuracy, refusing to invent numbers, staying on topic, and resisting prompt injection (OWASP LLM Top 10 2026).
- **Source:** the public RBC Royal Bank Credit Card Agreement (doc 15912, 01/2026). This is my own test bot built on a public document. It is not RBC's chatbot.
- **Status:** work in progress (December 2026).

## Planned stack
Python, pytest, one LLM API, GitHub Actions.

## Run the tests
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```
