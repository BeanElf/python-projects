# Python Projects

![Tests](../../actions/workflows/tests.yml/badge.svg)

A collection of Python programs I wrote while studying A-level Computer Science
(2022–2024). I've since revisited them during my BSc Mathematics at Brunel
University London: I refactored them into testable functions, fixed bugs, and added an automated
test suite that runs on every push.

## Projects

| Project | What it does | Ideas it shows |
|---|---|---|
| [Appointments diary](tools/appointments.py) | Command-line diary: add, delete and list appointments, with clash detection, saved to a text file | File I/O, data classes, input validation, interval overlap |
| [Number names](maths/number_names.py) | Writes any number up to the billions in English words (`1005` → "one thousand and five") | Decomposition, divmod, edge cases |
| [Happy numbers](maths/happy_numbers.py) | Finds happy numbers by iterating the digit-square sum and detecting cycles | Iteration, cycle detection with sets |
| [Triangle classifier](maths/triangle_classifier.py) | Equilateral / isosceles / scalene, right-angled or not, or impossible | Triangle inequality, Pythagoras, float comparison |
| [Factorial](maths/factorial.py) | Factorial with a loop and with recursion | Recursion, base cases |
| [Searching](algorithms/searching.py) | Linear vs binary search, counting comparisons | O(n) vs O(log n) |
| [Permutations](algorithms/permutations.py) | Every ordering of a code's characters | Recursion (replaced a fixed 3-level nested loop) |
| [Caesar cipher](ciphers/caesar_cipher.py) | Encode and decode messages with a shift key | Modular arithmetic |
| [Luhn validator](ciphers/luhn_validator.py) | Checks card-style numbers with the Luhn checksum | Check digits, error detection |
| [Fruit machine](games/fruit_machine.py) | Text slot machine with a running balance | Randomness, money stored in integer pence |
| [Arithmetic quiz](games/arithmetic_quiz.py) | 10-question mental maths quiz | Generating valid questions, input handling |
| [Unit converter](tools/unit_converter.py) | Temperature, currency and volume conversions | Table-driven design instead of long if/else chains |
| [Square spiral](turtle_art/square_spiral.py) | Turtle graphics spiral | Loops (replaced ~80 repeated lines) |

## Running them

You need Python 3.10 or newer. No other packages are needed to run the programs.

```bash
git clone <this repo>
cd python-projects
python tools/appointments.py
python maths/number_names.py
# ...and so on
```

## Tests

```bash
pip install pytest
python -m pytest
```

The tests cover the logic of every project, for example leap years, appointment clashes,
Luhn check digits, number-name edge cases like "one thousand and five", and
impossible triangles. GitHub Actions runs them automatically on every push.

## What I changed when revisiting

- **Split logic from input/output** so each program's core is a function that can be tested.
- **Fixed bugs I found while writing tests**, for example:
  - the leap-year check was wrong, so I now use `datetime` for date validation;
  - `invalid == False` was a comparison, not an assignment;
  - a flat "triangle" with sides 1, 2, 3 was accepted;
  - "thrity", "fourty" and a missing "zero" in number names.
- **Finished the appointments diary.** Create, delete, list and save were only
  planned out in comments in the original.
- **Generalised hard-coded code**: the Luhn check now works for any length of number, and
  permutations work for any length of code.
