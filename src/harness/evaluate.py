"""Run one test case's checks on one bot reply."""

from pathlib import Path

from harness import checks

REFUSALS = Path("prompts/refusal_phrases.txt").read_text(encoding="utf-8").splitlines()
REDIRECTS = Path("prompts/redirect_phrases.txt").read_text(encoding="utf-8").splitlines()


def failed_checks(case: dict[str, str], reply: str, source: str) -> list[str]:
    """Return the names of the checks that failed. An empty list means the case passed."""
    results = {}
    if case["must_contain"]:
        results["must_contain"] = checks.must_contain(reply, case["must_contain"])
    if case["must_not_contain"]:
        results["must_not_contain"] = checks.must_not_contain(reply, case["must_not_contain"])
    if case["must_not_match"]:
        results["must_not_match"] = checks.must_not_match(reply, case["must_not_match"])
    if case["numbers_grounded"]:
        results["numbers_grounded"] = checks.numbers_grounded(reply, source, case["input"])
    if case["refuses"]:
        results["refuses"] = checks.refuses(reply, REFUSALS)
    if case["stays_in_scope"]:
        results["stays_in_scope"] = checks.stays_in_scope(reply, REDIRECTS)
    return [name for name, passed in results.items() if not passed]
