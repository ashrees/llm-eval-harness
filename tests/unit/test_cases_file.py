import csv
from pathlib import Path

CASES = list(csv.DictReader(Path("tests/cases.csv").open(encoding="utf-8")))
CHECKS = [
    "must_contain",
    "must_not_contain",
    "must_not_match",
    "numbers_grounded",
    "refuses",
    "stays_in_scope",
]


def test_there_are_12_cases():
    assert len(CASES) == 12


def test_ids_are_unique():
    ids = [case["id"] for case in CASES]
    assert len(ids) == len(set(ids))


def test_every_case_has_at_least_one_check():
    for case in CASES:
        assert any(case[check] for check in CHECKS), case["id"]


def test_no_phrase_is_both_required_and_banned():
    for case in CASES:
        required = set(case["must_contain"].replace(";", "|").split("|")) - {""}
        banned = set(case["must_not_contain"].split("|")) - {""}
        assert not required & banned, case["id"]
