"""
checker.py — Core password analysis logic.

This module contains all the functions that analyze a password's strength.
Each function does one job (Single Responsibility Principle — a good habit!).
"""

import re

# ──────────────────────────────────────────────
# Common weak passwords list
# In a real project you'd load this from a file.
# ──────────────────────────────────────────────
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "monkey", "1234567", "letmein", "trustno1", "dragon",
    "baseball", "iloveyou", "master", "sunshine", "ashley",
    "bailey", "passw0rd", "shadow", "123123", "654321",
    "superman", "qazwsx", "michael", "football", "password1",
    "password123", "admin", "welcome", "login", "admin123",
}


# ──────────────────────────────────────────────
# Individual check functions
# Each returns True/False and is easy to test.
# ──────────────────────────────────────────────

def has_min_length(password: str, min_len: int = 8) -> bool:
    """Return True if password meets the minimum length."""
    return len(password) >= min_len


def has_uppercase(password: str) -> bool:
    """Return True if password contains at least one uppercase letter (A-Z)."""
    # re.search returns a Match object (truthy) or None (falsy)
    return bool(re.search(r"[A-Z]", password))


def has_lowercase(password: str) -> bool:
    """Return True if password contains at least one lowercase letter (a-z)."""
    return bool(re.search(r"[a-z]", password))


def has_digit(password: str) -> bool:
    """Return True if password contains at least one digit (0-9)."""
    return bool(re.search(r"\d", password))


def has_special_char(password: str) -> bool:
    """
    Return True if password contains at least one special character.
    The character class covers common symbols found on most keyboards.
    """
    return bool(re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?`~]", password))


def is_common_password(password: str) -> bool:
    """Return True if the password is in the known weak-password list."""
    # .lower() so the check is case-insensitive
    return password.lower() in COMMON_PASSWORDS


# ──────────────────────────────────────────────
# Main analysis function
# Runs all checks and returns a structured result.
# ──────────────────────────────────────────────

def analyze_password(password: str) -> dict:
    """
    Run all checks on a password and return a results dictionary.

    Returns a dict with:
        - checks   : dict of individual pass/fail results
        - score    : int  (0–5, one point per passing check)
        - strength : str  ("Weak", "Medium", or "Strong")
        - tips     : list of improvement suggestions
        - common   : bool (True if it's a well-known weak password)
    """

    # Run every check and store results
    checks = {
        "min_length":    has_min_length(password),
        "uppercase":     has_uppercase(password),
        "lowercase":     has_lowercase(password),
        "digit":         has_digit(password),
        "special_char":  has_special_char(password),
    }

    common = is_common_password(password)

    # Score = number of checks that passed (max 5)
    score = sum(checks.values())

    # If it's a common password, cap the score at 1 regardless
    if common:
        score = min(score, 1)

    # Map score → strength label
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    # Build personalised improvement tips
    tips = _build_tips(checks, common, password)

    return {
        "checks":   checks,
        "score":    score,
        "strength": strength,
        "tips":     tips,
        "common":   common,
    }


def _build_tips(checks: dict, common: bool, password: str) -> list[str]:
    """
    Internal helper — builds a list of actionable improvement tips
    based on which checks failed.

    Prefixed with _ to signal it's a private/internal function.
    """
    tips = []

    if common:
        tips.append("This is one of the most commonly used passwords — avoid it entirely.")

    if not checks["min_length"]:
        tips.append(f"Use at least 8 characters (yours has {len(password)}).")

    if not checks["uppercase"]:
        tips.append("Add at least one uppercase letter (e.g. A–Z).")

    if not checks["lowercase"]:
        tips.append("Add at least one lowercase letter (e.g. a–z).")

    if not checks["digit"]:
        tips.append("Include at least one number (0–9).")

    if not checks["special_char"]:
        tips.append("Add a special character like !, @, #, $, or %.")

    if not tips:
        tips.append("Great job! Consider using a password manager to store it safely.")

    return tips
