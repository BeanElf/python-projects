"""Happy numbers.

A number is "happy" if repeatedly replacing it with the sum of the squares
of its digits eventually reaches 1. Unhappy numbers fall into a cycle that
never contains 1, so we stop as soon as a value repeats.

Example: 19 -> 1² + 9² = 82 -> 68 -> 100 -> 1, so 19 is happy.
"""


def digit_square_sum(n: int) -> int:
    """Return the sum of the squares of the digits of n."""
    return sum(int(d) ** 2 for d in str(n))


def is_happy(n: int) -> bool:
    """Return True if n is a happy number."""
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = digit_square_sum(n)
    return n == 1


def first_happy_numbers(count: int) -> list[int]:
    """Return the first `count` happy numbers."""
    found = []
    n = 1
    while len(found) < count:
        if is_happy(n):
            found.append(n)
        n += 1
    return found


if __name__ == "__main__":
    how_many = int(input("How many happy numbers would you like? "))
    print(", ".join(str(n) for n in first_happy_numbers(how_many)))
