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

---

## 2026-12-24
- Done: `numbers_grounded` written; missing unit tests added (16 passing).
- Next: GitHub Action; the last three checks.
- Blockers: none.

---

## 2026-12-26
- Done: GitHub Actions runs the unit tests on every push.
- Next: `must_not_match`, `refuses` and `stays_in_scope`; test cases as CSV.
- Blockers: none.

---

## 2026-12-27
- Done: all six checks finished; 12 test cases in `tests/cases.csv` with file checks; poisoned source copy for TC-09; `bot.py` answers from the agreement (Gemini 3.5 Flash-Lite). 26 unit tests passing. TC-06 and TC-09 passed when run by hand.
- Next: cache replies to disk; run all 12 cases with one command and log the results.
- Blockers: none.

---

## 2026-12-29
- Done: reply cache; evaluator; runner for all 12 cases with saved results. First run scored 11 of 12. Opened Issue #1 for TC-05a. Moved the agreement out of the system prompt.
- Next: retry after a rate limit; run each case several times.
- Blockers: none.

---

## 2026-12-30
- Done: wait and retry when the API is busy; pass rates over several runs; report script. Tested a new prompt rule for Issue #1. It fixed most of the bug but the bot said "unlimited" in 4 of 20 runs of TC-09, so it was not kept. README, test plan and learning log updated.
- Next: more test cases; a small web page for the bot; Playwright tests.
- Blockers: none.
