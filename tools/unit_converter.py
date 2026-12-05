"""Menu-driven converter for temperature, currency and volume.

Conversions are stored in a table instead of a long chain of if/else
statements, so adding a new unit is one line. Exchange rates are fixed
example values, not live rates.
"""

TEMPERATURE = {
    ("C", "F"): lambda x: x * 9 / 5 + 32,
    ("F", "C"): lambda x: (x - 32) * 5 / 9,
}

# Example rates: how many of each currency one pound buys
GBP_RATES = {"GBP": 1.0, "EUR": 1.15, "USD": 1.27}

LITRES_PER_PINT = 0.568261


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    if from_unit == to_unit:
        return value
    return TEMPERATURE[(from_unit, to_unit)](value)


def convert_currency(amount: float, from_cur: str, to_cur: str) -> float:
    return amount / GBP_RATES[from_cur] * GBP_RATES[to_cur]


def convert_volume(amount: float, from_unit: str, to_unit: str) -> float:
    if from_unit == to_unit:
        return amount
    return amount * LITRES_PER_PINT if from_unit == "pints" else amount / LITRES_PER_PINT


def choose(prompt: str, options: list[str]) -> str:
    """Ask until the user types one of the options (case-insensitive)."""
    lookup = {o.upper(): o for o in options}
    while True:
        answer = input(f"{prompt} {options}: ").strip().upper()
        if answer in lookup:
            return lookup[answer]
        print("Invalid - please re-enter!")


def ask_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


if __name__ == "__main__":
    while True:
        kind = choose("Convert what?", ["temperature", "currency", "volume"])
        if kind == "temperature":
            a = choose("From", ["C", "F"])
            b = choose("To", ["C", "F"])
            x = ask_number("Value: ")
            print(f"{x:.2f}°{a} = {convert_temperature(x, a, b):.2f}°{b}")
        elif kind == "currency":
            a = choose("From", list(GBP_RATES))
            b = choose("To", list(GBP_RATES))
            x = ask_number("Amount: ")
            print(f"{x:.2f} {a} = {convert_currency(x, a, b):.2f} {b}")
        else:
            a = choose("From", ["pints", "litres"])
            b = choose("To", ["pints", "litres"])
            x = ask_number("Amount: ")
            print(f"{x:.2f} {a} = {convert_volume(x, a, b):.2f} {b}")
        if choose("Another conversion?", ["Y", "N"]) == "N":
            break
