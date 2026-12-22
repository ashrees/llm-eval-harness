import pytest

from harness.checks import must_contain, must_not_contain

RULE = "in full;no interest|grace period"


def test_must_contain_passes_when_all_groups_match():
    assert must_contain("Pay in full and you get no interest.", RULE)



@pytest.mark.parametrize("bad_rule", ["", "in full;", "in full|"])
def test_empty_phrase_raises_error(bad_rule):
    with pytest.raises(ValueError):
        must_contain("any reply", bad_rule)
