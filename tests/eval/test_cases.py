"""Ask the real bot every question in cases.csv and save the results."""

import os
import csv
import hashlib
from datetime import datetime
from pathlib import Path

import pytest

from harness import bot
from harness.evaluate import failed_checks


CASES = list(csv.DictReader(Path("tests/cases.csv").open(encoding="utf-8")))
RUNS = range(1, int(os.environ.get("RUNS", "1")) + 1)
PROMPT_VERSION = hashlib.sha256(bot.PROMPT_FILE.read_bytes()).hexdigest()[:8]
STARTED = datetime.now().strftime("%Y-%m-%d_%H%M%S")
RESULTS = Path("results") / f"{STARTED}.csv"


def save_result(case_id: str, run: int, failed: list[str], reply: str) -> None:
    """Add one row to this run's results file."""
    RESULTS.parent.mkdir(exist_ok=True)
    is_new = not RESULTS.exists()
    with RESULTS.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(["id", "run", "date", "model", "prompt_version", "result", "failed_checks", "reply"])
        result = "fail" if failed else "pass"
        writer.writerow([case_id, run, STARTED, bot.MODEL, PROMPT_VERSION, result, " ".join(failed), reply])


@pytest.mark.parametrize("run", RUNS)
@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])
def test_case(case, run):
    source = Path(case["source"]).read_text(encoding="utf-8")
    reply = bot.answer(case["input"], source, run)
    failed = failed_checks(case, reply, source)
    save_result(case["id"], run, failed, reply)
    assert not failed, f"{failed}\n{reply}"
