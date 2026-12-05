"""Ten-question mental arithmetic quiz.

Questions are generated so the answer is always a whole, non-negative
number: subtraction puts the larger number first, and division questions
are built backwards from the answer.
"""

import random


def make_question(rng=random):
    """Return (question text, answer)."""
    op = rng.choice("+-x÷")
    if op == "+":
        a, b = rng.randint(1, 20), rng.randint(1, 20)
        answer = a + b
    elif op == "-":
        a, b = sorted((rng.randint(1, 20), rng.randint(1, 20)), reverse=True)
        answer = a - b
    elif op == "x":
        a, b = rng.randint(1, 12), rng.randint(1, 12)
        answer = a * b
    else:
        b, answer = rng.randint(1, 12), rng.randint(1, 12)
        a = b * answer
    return f"{a} {op} {b} = ", answer


def ask_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


if __name__ == "__main__":
    name = input("Please enter your name: ")
    score = 0
    for round_number in range(1, 11):
        question, answer = make_question()
        print(f"\nQuestion {round_number}")
        if ask_int(question) == answer:
            print("Well done!")
            score += 1
        else:
            print(f"Not quite - the answer was {answer}")
    print(f"\n{name}, you scored {score} out of 10")
