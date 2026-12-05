"""List every ordering of a code's characters.

My first version used three nested loops, which only worked for exactly
four characters. This version uses recursion, so it works for any length:
fix each character in turn as the first one, then permute the rest.
"""


def permutations(text: str) -> list[str]:
    if len(text) <= 1:
        return [text]
    result = []
    for i, first in enumerate(text):
        rest = text[:i] + text[i + 1:]
        for perm in permutations(rest):
            result.append(first + perm)
    return result


def read_unique_code(length: int = 4) -> str:
    """Ask until the user enters `length` digits with no repeats."""
    while True:
        code = input(f"Enter a {length}-digit code with no repeated digits: ")
        if len(code) == length and code.isdigit() and len(set(code)) == length:
            return code
        print("Invalid - please re-enter!")


if __name__ == "__main__":
    code = read_unique_code()
    perms = permutations(code)
    print(f"{len(perms)} possible orderings:")
    print(" ".join(perms))
