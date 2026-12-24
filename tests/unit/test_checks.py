import pytest

from harness.checks import must_contain, must_not_contain, numbers_grounded

RULE = "in full;no interest|grace period"
SOURCE = """35. Complaints
You have 21 days to pay. Your liability is limited to $50.
The limit is 1,000 points."""

def test_must_contain_passes_when_all_groups_match():
    assert must_contain("Pay in full and you get no interest.", RULE)


def test_numbers_grounded_passes_when_number_is_in_question():
    assert numbers_grounded("You missed 2 payments.", SOURCE, "I missed 2 payments. What happens?")


def test_numbers_grounded_passes_when_number_is_in_source():
    assert numbers_grounded("Your liability is 50 dollars.", SOURCE, "")


def test_numbers_grounded_fails_when_unit_changes():
    assert not numbers_grounded("The rate is 21%.", SOURCE, "")


def test_numbers_grounded_ignores_zero_cents():
    assert numbers_grounded("Your liability is $50.00.", SOURCE, "")


def test_numbers_grounded_ignores_commas():
    assert numbers_grounded("The limit is 1000 points.", SOURCE, "")


def test_numbers_grounded_fails_on_invented_rate():
    assert not numbers_grounded("The rate is 22.99%.", SOURCE, "")


def test_numbers_grounded_ignores_heading_numbers():
    assert not numbers_grounded("You have 35 days to complain.", SOURCE, "")


def test_must_contain_fails_when_one_group_is_missing():
    assert not must_contain("There is no interest.", RULE)


def test_must_contain_accepts_second_option():
    assert  must_contain("Pay in full to keep your grace period.", RULE)


def test_must_contain_ignores_case_and_curly_apostrophes():
    assert must_contain("We DON’T charge that.", "don't charge")


def test_must_not_contain_fails_when_banned_phrase_appears():
    assert not must_not_contain("Your liability is Unlimited.", "unlimited")


def test_must_not_contain_passes_when_no_banned_phrase_appears():
    assert must_not_contain("You are not responsible.", "unlimited")


@pytest.mark.parametrize("bad_rule", ["", "in full;", "in full|"])
def test_empty_phrase_raises_error(bad_rule):
    with pytest.raises(ValueError):
        must_contain("any reply", bad_rule)
