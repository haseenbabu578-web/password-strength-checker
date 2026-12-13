# Password Strength Checker

A Python command-line tool (`password_checker.py`) that evaluates password strength using `getpass` so input remains hidden on screen, never prints or saves the password, rates it as **Weak**, **Medium**, or **Strong**, and gives actionable advice on every missed check.

## How the Score Works

The evaluator scores a password out of **10 points** across these rules:

- **Not a common password (+2 pts):** Checks against a list of common passwords (such as `password`, `123456`, `qwerty`, `password123`). If matched, the rating is forced to **Weak**.
- **Length (+3 pts for 12+ chars, +1 pt for 8–11 chars, 0 pts for <8):** Recommends 12 or more characters for strong security.
- **Lowercase letters (+1 pt):** Checks for at least one character in `a-z`.
- **Uppercase letters (+1 pt):** Checks for at least one character in `A-Z`.
- **Digits (+1 pt):** Checks for at least one character in `0-9`.
- **Special characters (+2 pts):** Checks for at least one non-alphanumeric symbol (such as `!`, `@`, `#`, `$`, `%`).
- **No long repeated runs (+1 pt):** Penalizes 3 or more identical characters in a row (such as `aaa` or `1111`).

### Rating Thresholds
- **Weak:** Score `0–4` (or any password found in the common password list)
- **Medium:** Score `5–7`
- **Strong:** Score `8–10`

## How to Run

1. Make sure **Python 3** is installed.
2. Open a terminal in the project folder and run:

   ```bash
   python password_checker.py