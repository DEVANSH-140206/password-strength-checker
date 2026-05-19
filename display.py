"""
display.py — Terminal output formatting.

All the "how it looks" code lives here, separate from the logic.
This separation makes it easy to swap in a GUI later without
touching checker.py at all.
"""

# ANSI escape codes let us add colour to terminal text.
# They work on macOS, Linux, and Windows 10+ terminals.
RESET  = "\033[0m"
BOLD   = "\033[1m"
RED    = "\033[91m"
YELLOW = "\033[93m"
GREEN  = "\033[92m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
DIM    = "\033[2m"


# ──────────────────────────────────────────────
# Small helper utilities
# ──────────────────────────────────────────────

def _color(text: str, color_code: str) -> str:
    """Wrap text in an ANSI colour code."""
    return f"{color_code}{text}{RESET}"


def _tick_cross(passed: bool) -> str:
    """Return a green ✔ or red ✘ depending on the boolean."""
    return _color("✔", GREEN) if passed else _color("✘", RED)


def _strength_color(strength: str) -> str:
    """Return the strength label styled with an appropriate colour."""
    colors = {
        "Weak":   RED,
        "Medium": YELLOW,
        "Strong": GREEN,
    }
    color = colors.get(strength, WHITE)
    return f"{BOLD}{color}{strength}{RESET}"


def _score_bar(score: int, max_score: int = 5) -> str:
    """
    Build a simple visual progress bar from the score.
    e.g.  score=3  →  [███░░]
    """
    filled = "█" * score
    empty  = "░" * (max_score - score)

    # Colour the bar based on how full it is
    if score <= 2:
        bar_color = RED
    elif score <= 4:
        bar_color = YELLOW
    else:
        bar_color = GREEN

    return f"{bar_color}[{filled}{empty}]{RESET}  {score}/{max_score}"


# ──────────────────────────────────────────────
# Main display function
# ──────────────────────────────────────────────

def print_banner() -> None:
    """Print a styled welcome banner."""
    print()
    print(_color("╔══════════════════════════════════════╗", CYAN))
    print(_color("║", CYAN) + BOLD + "   🔐  Password Strength Checker       " + RESET + _color("║", CYAN))
    print(_color("╚══════════════════════════════════════╝", CYAN))
    print()


def print_results(result: dict) -> None:
    """
    Pretty-print the full analysis result to the terminal.

    Parameters
    ----------
    result : dict
        The dictionary returned by checker.analyze_password()
    """
    checks   = result["checks"]
    score    = result["score"]
    strength = result["strength"]
    tips     = result["tips"]
    common   = result["common"]

    # ── Section separator ──
    print(_color("─" * 42, DIM))

    # ── Strength headline ──
    print(f"  {BOLD}Strength :{RESET}  {_strength_color(strength)}")
    print(f"  {BOLD}Score    :{RESET}  {_score_bar(score)}")

    # ── Common password warning ──
    if common:
        print()
        print(f"  {RED}{BOLD}⚠  This password appears on common-password lists!{RESET}")

    # ── Individual checks ──
    print()
    print(f"  {BOLD}{CYAN}Checks:{RESET}")

    check_labels = {
        "min_length":   "At least 8 characters",
        "uppercase":    "Uppercase letter  (A–Z)",
        "lowercase":    "Lowercase letter  (a–z)",
        "digit":        "Number            (0–9)",
        "special_char": "Special character (!@#…)",
    }

    for key, label in check_labels.items():
        icon = _tick_cross(checks[key])
        print(f"    {icon}  {label}")

    # ── Tips ──
    print()
    print(f"  {BOLD}{CYAN}Suggestions:{RESET}")
    for tip in tips:
        print(f"    {YELLOW}→{RESET}  {tip}")

    print(_color("─" * 42, DIM))
    print()


def print_goodbye() -> None:
    """Print a brief exit message."""
    print(_color("  Stay safe online! 👋", DIM))
    print()
