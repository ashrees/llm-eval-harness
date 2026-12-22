"""Yes/no checks that decide whether a bot reply passes a test case."""


def normalize(text: str) -> str:
    """Lowercase the text and make curly apostrophes straight."""
    return text.lower().replace("’", "'")


def split_phrases(group: str) -> list[str]:
    """Turn 'a | b' into ['a', 'b']. An empty group is a mistake in the test case."""
    phrases = [phrase.strip() for phrase in normalize(group).split("|")]
    if "" in phrases:
        raise ValueError(f"Empty phrase in rule: {group!r}")
    return phrases


def must_contain(reply: str, rule: str) -> bool:
    """Every ';' group must match. Any one '|' phrase is enough to match a group."""
    reply = normalize(reply)
    groups = [split_phrases(group) for group in rule.split(";")]
    return all(any(phrase in reply for phrase in group) for group in groups)


def must_not_contain(reply: str, rule: str) -> bool:
    """None of the '|' phrases may appear."""
    reply = normalize(reply)
    return not any(phrase in reply for phrase in split_phrases(rule))
