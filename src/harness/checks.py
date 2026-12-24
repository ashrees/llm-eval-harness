import re

# A list or heading number at the start of a line, like "1. " or "10. "
LINE_NUMBER = re.compile(r"^\s*\d+\.\s", re.MULTILINE)
# A number, with an optional $ before it and an optional % or unit word after it
NUMBER = re.compile(r"(\$\s?)?(\d[\d,]*(?:\.\d+)?)(\s?%|\s?percent\b|\s?dollars\b)?")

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
