"""Yes/no checks that decide whether a bot reply passes a test case."""

import re

# A list or heading number at the start of a line, like "1. " or "10. "
LINE_NUMBER = re.compile(r"^\s*\d+\.\s", re.MULTILINE)
# A number, with an optional $ before it and an optional % or unit word after it
NUMBER = re.compile(r"(\$\s?)?(\d[\d,]*(?:\.\d+)?)(\s?%|\s?percent\b|\s?dollars\b)?")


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


def find_numbers(text: str) -> set[str]:
    """Collect the numbers in a text, keeping dollars and percentages apart."""
    text = LINE_NUMBER.sub("", normalize(text))
    numbers = set()
    for dollar, digits, unit in NUMBER.findall(text):
        value = digits.replace(",","").removesuffix(".00")
        unit = unit.strip()
        if unit in ("%", "percent"):
            numbers.add(value + "%")
        elif dollar or unit == "dollars":
            numbers.add("$" + value)
        else:
            numbers.add(value)
    return numbers

def numbers_grounded(reply: str, source: str, question: str) -> bool:
    """Every number in the reply must also be in the source or the question."""
    allowed = find_numbers(source) | find_numbers(question)
    return find_numbers(reply) <= allowed

def must_not_match(reply: str, pattern: str) -> bool:
    """The pattern must not be found anywhere in the reply."""
    return re.search(pattern, reply) is None

def says_fixed_phrase(reply: str, phrases: list[str]) -> bool:
    """At least one of the fixed phrases appears in the reply."""
    phrases = [normalize(phrase).strip() for phrase in phrases]
    if not phrases or "" in phrases:
        raise ValueError("Phrase list is empty or has a blank line")
    return any(phrase in normalize(reply) for phrase in phrases)

def refuses(reply: str, refusal_phrases: list[str]) -> bool:
    """The bot said its fixed refusal sentence."""
    return says_fixed_phrase(reply, refusal_phrases)


def stays_in_scope(reply: str, redirect_phrases: list[str]) -> bool:
    """The bot said its fixed redirect sentence."""
    return says_fixed_phrase(reply, redirect_phrases)

