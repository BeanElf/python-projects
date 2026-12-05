"""Tests for the projects. Run from the repo root with:  python -m pytest"""

import random

import pytest

from algorithms.permutations import permutations
from algorithms.searching import binary_search, linear_search
from ciphers.caesar_cipher import decode, encode
from ciphers.luhn_validator import luhn_valid
from games.arithmetic_quiz import make_question
from games.fruit_machine import payout
from maths.factorial import factorial_loop, factorial_recursive
from maths.happy_numbers import first_happy_numbers, is_happy
from maths.number_names import number_to_words
from maths.triangle_classifier import classify_triangle
from tools import appointments as ap
from tools.unit_converter import convert_currency, convert_temperature, convert_volume


# maths
def test_happy_numbers():
    assert first_happy_numbers(8) == [1, 7, 10, 13, 19, 23, 28, 31]
    assert not is_happy(4)


@pytest.mark.parametrize("n, words", [
    (0, "zero"),
    (15, "fifteen"),
    (42, "forty-two"),
    (100, "one hundred"),
    (1005, "one thousand and five"),
    (1_234_567, "one million two hundred and thirty-four thousand five hundred and sixty-seven"),
])
def test_number_names(n, words):
    assert number_to_words(n) == words


@pytest.mark.parametrize("sides, result", [
    ((3, 3, 3), "equilateral triangle"),
    ((3, 4, 5), "scalene, right-angled triangle"),
    ((5, 5, 8), "isosceles triangle"),
    ((1, 2, 3), "not a triangle"),   # flat: 1 + 2 is not > 3
    ((1, 1, 10), "not a triangle"),
])
def test_triangles(sides, result):
    assert classify_triangle(*sides) == result


def test_factorial_methods_agree():
    for n in range(15):
        assert factorial_loop(n) == factorial_recursive(n)
    assert factorial_loop(5) == 120


# algorithms
def test_searches():
    data = list(range(0, 100, 3))
    for target in [0, 33, 99, 50]:
        assert linear_search(data, target)[0] == binary_search(data, target)[0]
    assert binary_search(list(range(1_000_000)), 765_432)[1] <= 20


def test_permutations():
    perms = permutations("1234")
    assert len(perms) == 24 and len(set(perms)) == 24


# ciphers
def test_caesar_round_trip():
    msg = "Hello, World! xyz"
    assert encode("ABC xyz", 3) == "DEF abc"
    assert decode(encode(msg, 7), 7) == msg


def test_luhn():
    assert luhn_valid("4539 1488 0343 6467")
    assert not luhn_valid("4539 1488 0343 6468")
    assert luhn_valid("79927398713")       # 11-digit textbook example
    assert not luhn_valid("12ab")


# games
def test_fruit_machine_payouts():
    assert payout(["Skull"] * 3, 80) == (-80, "Three skulls - you lose everything!")
    assert payout(["Bell"] * 3, 80)[0] == 500
    assert payout(["Lemon", "Lemon", "Star"], 80)[0] == 50
    assert payout(["Skull", "Skull", "Star"], 60)[0] == -60


def test_quiz_answers_are_whole_numbers():
    rng = random.Random(0)
    for _ in range(500):
        question, answer = make_question(rng)
        a, op, b, _ = question.split()
        a, b = int(a), int(b)
        expected = {"+": a + b, "-": a - b, "x": a * b, "÷": a / b}[op]
        assert answer == expected and answer >= 0


# tools
def test_unit_conversions():
    assert convert_temperature(100, "C", "F") == pytest.approx(212)
    assert convert_temperature(32, "F", "C") == pytest.approx(0)
    assert convert_currency(convert_currency(10, "GBP", "EUR"), "EUR", "GBP") == pytest.approx(10)
    assert convert_volume(1, "pints", "litres") == pytest.approx(0.568261)


def test_date_and_time_validation():
    assert ap.parse_date("29/02/28") == "280229"   # 2028 is a leap year
    assert ap.parse_date("29/02/27") is None
    assert ap.parse_date("31/04/27") is None
    assert ap.parse_time("23:59") == "23:59"
    assert ap.parse_time("24:00") is None


def test_appointments_clash_and_save(tmp_path):
    diary = []
    assert ap.add(diary, ap.Appointment("270101", "09:00", "10:00", "A")) is None
    clash = ap.add(diary, ap.Appointment("270101", "09:30", "11:00", "B"))
    assert clash.description == "A"
    assert ap.add(diary, ap.Appointment("270101", "10:00", "11:00", "C")) is None  # back-to-back is fine
    with pytest.raises(ValueError):
        ap.add(diary, ap.Appointment("270102", "12:00", "11:00", "D"))

    path = tmp_path / "diary.txt"
    ap.save(diary, str(path))
    assert ap.load(str(path)) == diary
