"""Command-line appointments diary.

Appointments are saved to a text file, one per line:

    YYMMDD|HH:MM|HH:MM|Description

Storing dates as YYMMDD means sorting the lines as text also sorts them
by date. New appointments are checked for clashes with existing ones.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime

DEFAULT_FILE = os.path.join(os.path.dirname(__file__), "appointments.txt")


@dataclass(order=True)
class Appointment:
    date: str    # YYMMDD
    start: str   # HH:MM
    end: str     # HH:MM
    description: str = ""

    def overlaps(self, other: Appointment) -> bool:
        """True if the two appointments are on the same day and their times overlap."""
        return self.date == other.date and self.start < other.end and other.start < self.end

    def to_line(self) -> str:
        return f"{self.date}|{self.start}|{self.end}|{self.description}"

    @classmethod
    def from_line(cls, line: str) -> Appointment:
        date, start, end, description = line.rstrip("\n").split("|", 3)
        return cls(date, start, end, description)

    def __str__(self) -> str:
        day = datetime.strptime(self.date, "%y%m%d").strftime("%a %d %b %Y")
        return f"{day}  {self.start}-{self.end}  {self.description}"


# ---------- validation ----------

def parse_date(text: str) -> str | None:
    """Turn DD/MM/YY into YYMMDD, or return None if it isn't a real date.

    datetime handles month lengths and leap years for us.
    """
    try:
        return datetime.strptime(text.strip(), "%d/%m/%y").strftime("%y%m%d")
    except ValueError:
        return None


def parse_time(text: str) -> str | None:
    """Return a valid 24-hour HH:MM time, or None."""
    try:
        return datetime.strptime(text.strip(), "%H:%M").strftime("%H:%M")
    except ValueError:
        return None


# ---------- file handling ----------

def load(path: str = DEFAULT_FILE) -> list[Appointment]:
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return sorted(Appointment.from_line(line) for line in f if line.strip())


def save(appointments: list[Appointment], path: str = DEFAULT_FILE) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for appt in sorted(appointments):
            f.write(appt.to_line() + "\n")


# ---------- diary operations ----------

def add(appointments: list[Appointment], new: Appointment) -> Appointment | None:
    """Add `new` unless it clashes; return the clashing appointment if it does."""
    if new.end <= new.start:
        raise ValueError("end time must be after start time")
    for existing in appointments:
        if existing.overlaps(new):
            return existing
    appointments.append(new)
    appointments.sort()
    return None


def find(appointments: list[Appointment], date: str, start: str) -> Appointment | None:
    for appt in appointments:
        if appt.date == date and appt.start == start:
            return appt
    return None


# ---------- user interface ----------

def ask(prompt: str, parser):
    while True:
        value = parser(input(prompt))
        if value is not None:
            return value
        print("Invalid - please re-enter!")


def main(path: str = DEFAULT_FILE) -> None:
    diary = load(path)
    print(f"Loaded {len(diary)} appointment(s).")
    while True:
        print("\nC = Create   D = Delete   L = List   X = Save and exit")
        choice = input("Choose C/D/L/X: ").strip().upper()

        if choice == "C":
            date = ask("Date (DD/MM/YY): ", parse_date)
            start = ask("Start time (HH:MM): ", parse_time)
            end = ask("End time (HH:MM): ", parse_time)
            desc = input("Description: ").replace("|", "/")
            try:
                clash = add(diary, Appointment(date, start, end, desc))
            except ValueError as err:
                print("Not added -", err)
                continue
            print(f"Clashes with: {clash}" if clash else "Appointment added.")

        elif choice == "D":
            date = ask("Date (DD/MM/YY): ", parse_date)
            start = ask("Start time (HH:MM): ", parse_time)
            appt = find(diary, date, start)
            if appt is None:
                print("Appointment not found!")
            elif input(f"Delete '{appt}'? [y/n]: ").strip().lower() == "y":
                diary.remove(appt)
                print("Deleted.")

        elif choice == "L":
            if not diary:
                print("No appointments.")
            for appt in diary:
                print(appt)

        elif choice == "X":
            save(diary, path)
            print("Saved. Goodbye!")
            break

        else:
            print("Invalid - please choose C, D, L or X.")


if __name__ == "__main__":
    main()
