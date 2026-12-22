# Progress

## 2026-12-21
- Done: repo setup; .env untracked; source.txt extracted in column order and verified; test plan checks fixed; system prompt and refusal phrases written. 
- Next: split refusal and redirect phrases into separate files; add requirements.txt and a script to create the poisoned source copy; choose LLM provider and set a spending limit. Then write checks.py with unit tests.
- Blockers: LLM provider not chosen yet.

---

## 2026-12-22
- Done: refusal and redirect phrases split into separate files; pytest set up; `must_contain` and `must_not_contain` written, with first unit tests (4 passing).
- Next: add the 5 missing unit tests; write `numbers_grounded` with tests; add the script that creates the poisoned source copy; add the LLM API key.
- Blockers: none.
