"""Classify a triangle from its three side lengths.

Uses the triangle inequality to reject impossible triangles, then reports
whether it is equilateral, isosceles or scalene, and whether it is
right-angled (by Pythagoras' theorem).
"""

import math


def classify_triangle(a: float, b: float, c: float) -> str:
    """Return a description such as 'isosceles, right-angled triangle'."""
    a, b, c = sorted((a, b, c))  # c is now the longest side
    if a <= 0 or a + b <= c:
        return "not a triangle"

    if a == b == c:
        return "equilateral triangle"

    kind = "isosceles" if a == b or b == c else "scalene"
    if math.isclose(a * a + b * b, c * c):
        kind += ", right-angled"
    return kind + " triangle"


if __name__ == "__main__":
    sides = [float(input(f"Length of side {i}: ")) for i in (1, 2, 3)]
    print("You have a", classify_triangle(*sides))
