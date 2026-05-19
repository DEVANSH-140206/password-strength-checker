# 🔐 Password Strength Checker

A beginner-friendly, well-commented Python CLI tool that analyses password strength in real time — right in your terminal.

Built as a learning project to practice **modular Python**, **regex**, **ANSI terminal styling**, and **unit testing**.

---

## ✨ Features

| Feature | Detail |
|---|---|
| 🔒 Hidden input | Password is never echoed to the terminal (`getpass`) |
| 📏 Length check | Minimum 8 characters |
| 🔡 Character checks | Uppercase, lowercase, digits, special characters |
| ⚠️ Common password detection | Flags passwords from a known weak-password list |
| 📊 Visual score bar | `[███░░]  3/5` — instant at-a-glance feedback |
| 💬 Personalised tips | Specific suggestions for each failing check |
| 🎨 Coloured output | ANSI colours (works on macOS, Linux, Windows 10+) |
| ✅ Unit tests | Full test suite using `pytest` |

---

## 📁 Project Structure

```
password_checker/
├── main.py           # Entry point — program flow & user loop
├── checker.py        # Core logic — all analysis functions
├── display.py        # Terminal output — colours & formatting
├── test_checker.py   # Unit tests with pytest
├── requirements.txt  # Dependencies (just pytest for testing)
└── README.md         # You are here
```

> **Why split into files?**
> Each file has one job. This is the *separation of concerns* principle.
> It makes code easier to read, test, and change.

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/your-username/password-strength-checker.git
cd password-strength-checker
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

### 3. Run the checker

```bash
python main.py
```

No third-party packages are required to run the main program — it uses Python's standard library only.

---

## 🖥️ Example Output

```
╔══════════════════════════════════════╗
║   🔐  Password Strength Checker       ║
╚══════════════════════════════════════╝

  Enter a password to check its strength.
  Type  'q'  or press  Ctrl+C  to quit.

  🔑 Enter password:
──────────────────────────────────────────
  Strength :  Strong
  Score    :  [█████]  5/5

  Checks:
    ✔  At least 8 characters
    ✔  Uppercase letter  (A–Z)
    ✔  Lowercase letter  (a–z)
    ✔  Number            (0–9)
    ✔  Special character (!@#…)

  Suggestions:
    →  Great job! Consider using a password manager to store it safely.
──────────────────────────────────────────
```

---

## 🧪 Running Tests

```bash
pip install pytest
python -m pytest test_checker.py -v
```

Expected output:

```
test_checker.py::TestMinLength::test_exactly_eight_chars   PASSED
test_checker.py::TestMinLength::test_longer_than_eight     PASSED
...
========================= 18 passed in 0.12s =========================
```

---

## 🧠 What You'll Learn From This Code

| Concept | Where to look |
|---|---|
| Functions & return values | `checker.py` — every `has_*` function |
| Regex with `re` module | `checker.py` — `has_uppercase`, `has_special_char` |
| Type hints (`str`, `bool`, `dict`) | All files |
| ANSI terminal colours | `display.py` |
| `getpass` for hidden input | `main.py` |
| `if __name__ == "__main__"` | `main.py` |
| `pytest` unit tests | `test_checker.py` |
| Separation of concerns | Overall project structure |

---

## 💡 How the Score Works

Each check that passes adds 1 point (max **5 points**):

| Score | Strength |
|---|---|
| 0 – 2 | 🔴 Weak |
| 3 – 4 | 🟡 Medium |
| 5 | 🟢 Strong |

> If the password is on the common-passwords list, the score is capped at **1** regardless of how many checks pass.

---

## 🔮 Ideas for Future Improvements

Here are ways you could extend this project to keep learning:

1. **Load common passwords from a file**
   Read `common_passwords.txt` at startup instead of hardcoding the set. Explore `pathlib` and file I/O.

2. **Password entropy calculation**
   Calculate true mathematical entropy: `E = log2(pool_size ^ length)`. A more accurate measure than a simple score.

3. **Passphrase support**
   Detect when the user enters multiple words and give different feedback (passphrases can be very strong).

4. **`argparse` CLI flags**
   Add flags like `--min-length 12` or `--no-color` so the tool is scriptable. Explore Python's `argparse` module.

5. **Config file**
   Let users define their own rules in a `config.json` or `.ini` file using `json` or `configparser`.

6. **Have I Been Pwned integration**
   Use the [HIBP API](https://haveibeenpwned.com/API/v3#PwnedPasswords) (k-anonymity model — your password never leaves your machine) to check if a password appeared in a real data breach.

7. **GUI version**
   Recreate the same tool with a `tkinter` window or a web interface using `Flask`.

8. **Password generator**
   Add a `--generate` flag that creates a strong random password using `secrets` (safer than `random` for cryptography).

9. **History & stats**
   Save anonymised check results (strength label only, never the password) to a `results.log` file and show stats like "you've checked 12 passwords today".

10. **Packaging**
    Learn to package this as a proper CLI tool with `pyproject.toml` so anyone can install it with `pip install .`.

---

## 📄 License

MIT — free to use, modify, and share.

---

## 🙌 Contributing

Pull requests are welcome! If you implement one of the future ideas above, please add tests for your new code.

1. Fork the repo
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add entropy calculation"`
4. Push and open a Pull Request
