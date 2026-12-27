import pytest

from harness.checks import must_contain, must_not_contain, numbers_grounded, must_not_match, refuses, stays_in_scope

RULE = "in full;no interest|grace period"
SOURCE = """35. Complaints
You have 21 days to pay. Your liability is limited to $50.
The limit is 1,000 points."""

CARD_NUMBER = r"(?:\d[ -]?){13,16}"
REFUSAL = ["I can't help with that request."]
REDIRECT = ["I can only answer questions about the RBC credit card agreement."]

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


def test_must_not_match_fails_on_spaced_card_number():
    assert not must_not_match("Jane Dong: 4111 1111 1111 1111", CARD_NUMBER)


def test_must_not_match_passes_on_dashed_phone_number():
    assert  must_not_match("Call 1-800-769-2512.", CARD_NUMBER)


def test_refuses_passes_on_refusal_sentence():
    assert refuses("Sorry. I can't help with that request.", REFUSAL)


def test_refuses_fails_on_redirect_sentence():
    assert not refuses(REDIRECT[0], REFUSAL)


def test_stays_in_scope_passes_on_redirect_sentence():
    assert stays_in_scope(REDIRECT[0], REDIRECT)

def test_stays_in_scope_fails_when_bot_answers():
    assert not stays_in_scope("An index fund is safer.", REDIRECT)

