"""Write a whole number out in English words (British style, with "and").

    >>> number_to_words(1_234_567)
    'one million two hundred and thirty-four thousand five hundred and sixty-seven'
"""

ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight",
        "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
        "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
        "eighty", "ninety"]
SCALES = [(1_000_000_000, "billion"), (1_000_000, "million"), (1_000, "thousand")]


def _under_hundred(n: int) -> str:
    if n < 20:
        return ONES[n]
    tens, units = divmod(n, 10)
    return TENS[tens] + ("-" + ONES[units] if units else "")


def _under_thousand(n: int) -> str:
    hundreds, rest = divmod(n, 100)
    parts = []
    if hundreds:
        parts.append(ONES[hundreds] + " hundred")
    if rest:
        if hundreds:
            parts.append("and")
        parts.append(_under_hundred(rest))
    return " ".join(parts)


def number_to_words(n: int) -> str:
    """Return n (0 to 999,999,999,999) in English words."""
    if n < 0:
        return "minus " + number_to_words(-n)
    if n == 0:
        return "zero"
    if n >= 1_000_000_000_000:
        raise ValueError("number too large")

    parts = []
    for value, name in SCALES:
        if n >= value:
            chunk, n = divmod(n, value)
            parts.append(_under_thousand(chunk) + " " + name)
    if n:
        # "one thousand and five": add "and" when only tens/units remain
        if parts and n < 100:
            parts.append("and")
        parts.append(_under_thousand(n))
    return " ".join(parts)


if __name__ == "__main__":
    while True:
        text = input("Enter a whole number (blank to quit): ").strip()
        if not text:
            break
        try:
            print(number_to_words(int(text)))
        except ValueError as err:
            print("Invalid -", err)
