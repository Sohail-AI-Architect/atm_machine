"""In-memory teaching simulation. Never enter a real banking PIN."""
from decimal import Decimal
from getpass import getpass
import os
import re


def cents(value):
    raw = str(value).strip()
    if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,2})?", raw):
        raise ValueError("Enter an amount with at most two decimal places")
    amount = int(Decimal(raw) * 100)
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return amount


class ATM:
    def __init__(self, verify):
        self.verify = verify
        self.authenticated = False
        self.balance_cents = 100_000

    def check_pin(self, pin):
        self.authenticated = bool(self.verify(pin))
        return self.authenticated

    def check_balance(self):
        if not self.authenticated:
            raise PermissionError("Sign in first")
        return Decimal(self.balance_cents) / 100

    def deposit(self, amount):
        self.check_balance()
        self.balance_cents += cents(amount)

    def withdraw(self, amount):
        self.check_balance()
        debit = cents(amount)
        if debit > self.balance_cents:
            raise ValueError("Insufficient balance")
        self.balance_cents -= debit


def main():
    expected = os.environ.get("DEMO_PIN")
    if not expected:
        raise SystemExit("Set DEMO_PIN to a disposable simulation value")
    atm = ATM(lambda value: value == expected)
    if not atm.check_pin(getpass("Simulation PIN: ")):
        raise SystemExit("Incorrect simulation PIN")
    while True:
        choice = input("1 Balance | 2 Deposit | 3 Withdraw | 4 Exit > ")
        if choice == "4":
            return
        try:
            if choice in ("2", "3"):
                action = atm.deposit if choice == "2" else atm.withdraw
                action(input("Amount: "))
            print(f"Balance: {atm.check_balance():.2f}")
        except ValueError as exc:
            print(exc)


if __name__ == "__main__":
    main()
