"""
main.py — Entry point for the Password Strength Checker.

Run this file to start the program:
    python main.py

This file keeps the "program flow" separate from the logic (checker.py)
and the display (display.py). Good structure = easier to maintain.
"""

import getpass   # Built-in module — hides password input (no asterisks shown)
import sys

import checker   # Our analysis logic
import display   # Our terminal formatting


def run_checker() -> None:
    """
    Main application loop.

    Keeps asking the user to enter a password until they choose to quit.
    This is called a 'REPL' pattern (Read → Evaluate → Print → Loop).
    """

    display.print_banner()

    print("  Enter a password to check its strength.")
    print("  Type  'q'  or press  Ctrl+C  to quit.\n")

    while True:
        try:
            # getpass.getpass() prompts the user but does NOT echo
            # what they type — the terminal stays blank for privacy.
            password = getpass.getpass("  🔑 Enter password: ")

        except KeyboardInterrupt:
            # Gracefully handle Ctrl+C so the terminal doesn't look broken
            print()
            break

        # Allow the user to exit cleanly by typing 'q'
        if password.strip().lower() == "q":
            break

        # Edge case: user just pressed Enter without typing anything
        if not password:
            print("  ⚠  Please enter a password.\n")
            continue

        # Run the analysis and display the results
        result = checker.analyze_password(password)
        display.print_results(result)

        # Ask if they want to check another password
        again = input("  Check another password? (y/n): ").strip().lower()
        print()

        if again != "y":
            break

    display.print_goodbye()


# ──────────────────────────────────────────────
# Standard Python entry-point guard.
# Code inside this block only runs when you execute
# this file directly (python main.py), NOT when it's
# imported as a module by another script.
# ──────────────────────────────────────────────
if __name__ == "__main__":
    run_checker()
