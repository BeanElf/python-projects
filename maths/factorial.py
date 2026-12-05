"""Factorial, computed two ways: with a loop and with recursion."""


def factorial_loop(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    total = 1
    for k in range(2, n + 1):
        total *= k
    return total


def factorial_recursive(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1  # base case
    return n * factorial_recursive(n - 1)


if __name__ == "__main__":
    num = int(input("Please enter a number: "))
    print(f"{num}! = {factorial_loop(num)}")
