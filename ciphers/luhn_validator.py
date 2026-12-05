"""Check a card number with the Luhn algorithm.

The Luhn checksum catches every single-digit typo and most swaps of two
neighbouring digits. Starting from the rightmost digit, double every second
digit (subtracting 9 if the result is over 9), add everything up, and the
number is valid if the total is a multiple of 10.

Only use made-up test numbers such as 4539 1488 0343 6467, never a real card.
"""


def luhn_valid(number: str) -> bool:
    digits = number.replace(" ", "")
    if not digits.isdigit() or len(digits) < 2:
        return False
    total = 0
    for position, ch in enumerate(reversed(digits)):
        d = int(ch)
        if position % 2 == 1:   # every second digit from the right
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


if __name__ == "__main__":
    while True:
        number = input("Enter a number to check (blank to quit): ")
        if not number.strip():
            break
        print("Valid" if luhn_valid(number) else "Not valid")
