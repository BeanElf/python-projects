"""Text-based fruit machine.

You start with £1.00 and each spin costs 20p. Money is stored in pence
(whole numbers) so there are no floating-point rounding errors.
"""

import random

SYMBOLS = ["Cherry", "Bell", "Lemon", "Orange", "Star", "Skull"]
SPIN_COST = 20


def payout(reels: list[str], funds: int) -> tuple[int, str]:
    """Return (change in pence, message) for one spin's result."""
    skulls = reels.count("Skull")
    if skulls == 3:
        return -funds, "Three skulls - you lose everything!"
    if skulls == 2:
        return -min(funds, 100), "Two skulls - you lose £1"
    if reels[0] == reels[1] == reels[2] == "Bell":
        return 500, "Three bells - you win £5!"
    if reels[0] == reels[1] == reels[2]:
        return 100, "Three of a kind - you win £1"
    if len(set(reels)) == 2:
        return 50, "A pair - you win 50p"
    return 0, "No win this time"


def play(start_funds: int = 100) -> None:
    funds = start_funds
    while funds >= SPIN_COST:
        funds -= SPIN_COST
        reels = [random.choice(SYMBOLS) for _ in range(3)]
        print("\nYou spun:", " | ".join(reels))
        change, message = payout(reels, funds)
        funds += change
        print(message)
        print(f"You have £{funds / 100:.2f} left")
        if funds < SPIN_COST:
            print("Not enough money to keep playing.")
            break
        if input("Spin again? [y/n]: ").strip().lower().startswith("n"):
            break
    print(f"You finish with £{funds / 100:.2f}")


if __name__ == "__main__":
    play()
