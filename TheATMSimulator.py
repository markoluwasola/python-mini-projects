"""ATM Simulator - a console demo of basic banking transactions.

Learning project: credentials are demo values only. A real application would
store salted password hashes in a secure database, never plain text in code.
"""

import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from getpass import getpass

USERNAME = "Markllll"
PASSWORD = "1234"
PIN = "1990"
MAX_ATTEMPTS = 3
CENT = Decimal("0.01")


def secure_input(prompt):
    """Hide typing in a real terminal; allow piped input for automated tests."""
    if sys.stdin.isatty():
        return getpass(prompt)
    return input(prompt)


def money_prompt(prompt):
    """Ask for a positive amount and return it as a Decimal rounded to 2 places."""
    while True:
        raw = input(prompt).strip()
        try:
            amount = Decimal(raw)
        except InvalidOperation:
            print("Invalid input. Please enter a valid number.")
            continue
        if not amount.is_finite():
            print("Invalid input. Please enter a finite number.")
            continue
        if amount <= 0:
            print("Amount must be greater than zero. Try again.")
            continue
        return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def ask_yes_no(prompt):
    """Keep asking until the user answers yes or no."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please enter 'yes' or 'no'.")


def show_menu():
    print(
        "\nWhat would you like to do today?\n"
        "1. Check Balance\n"
        "2. Deposit Money\n"
        "3. Withdraw Money\n"
        "4. Exit\n"
    )


def main():
    balance = Decimal("10000.00")

    print("Welcome to the ATM Simulator!")
    for attempt in range(MAX_ATTEMPTS):
        username = input("Please enter your username: ").strip()
        password = secure_input("Please enter your password: ")
        if username == USERNAME and password == PASSWORD:
            print(f"Welcome, {username}!")
            break
        remaining = MAX_ATTEMPTS - attempt - 1
        print(f"Invalid username or password. Attempts remaining: {remaining}")
    else:
        print("Too many failed attempts. Please try again later.")
        return

    while True:
        show_menu()
        action = input("Please enter the number corresponding to your choice (1-4): ").strip()

        if action == "1":
            print(f"Your current balance is ${balance:.2f}")

        elif action == "2":
            amount = money_prompt("How much would you like to deposit? $")
            balance += amount
            print(f"Deposit successful. Your new balance is ${balance:.2f}")

        elif action == "3":
            for attempt in range(MAX_ATTEMPTS):
                pin = secure_input("Please enter your 4-digit PIN: ").strip()
                if not (pin.isdigit() and len(pin) == 4):
                    print("Invalid PIN. It must be exactly 4 digits.")
                    continue
                if pin == PIN:
                    print("PIN verified.")
                    break
                remaining = MAX_ATTEMPTS - attempt - 1
                print(f"Incorrect PIN. Attempts remaining: {remaining}")
            else:
                print("Too many failed PIN attempts. Returning to the menu.")
                continue

            amount = money_prompt("How much would you like to withdraw? $")
            if amount > balance:
                print(f"Insufficient funds. Your current balance is ${balance:.2f}")
                continue
            balance -= amount
            print(f"Withdrawal successful. Your new balance is ${balance:.2f}")

        elif action == "4":
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")
            continue

        if not ask_yes_no("Would you like another transaction? (yes/no): "):
            break

    print("Thank you for using the ATM Simulator. Don't forget to take your card!")
    print("Have a great day!")


if __name__ == "__main__":
    main()
