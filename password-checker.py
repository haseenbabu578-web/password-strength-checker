import getpass
import re

COMMON_PASSWORDS = {
    "password",
    "123456",
    "12345678",
    "123456789",
    "qwerty",
    "abc123",
    "password123",
    "admin",
    "letmein",
    "welcome",
}


def has_repeated_run(password: str, run_length: int = 3) -> bool:
    """Returns True if any character repeats `run_length` or more times consecutively."""
    if run_length <= 1 or not password:
        return False
    pattern = rf"(.)\1{{{run_length - 1},}}"
    return re.search(pattern, password) is not None


def evaluate_password(password: str) -> tuple[int, str, list[str]]:
    score = 0
    advice = []

    # 1. Common password check
    if password.lower() in COMMON_PASSWORDS:
        advice.append("Avoid common or easily guessed passwords (e.g., 'password', '123456', 'qwerty').")
    else:
        score += 2

    # 2. Length check (12+ is strong; 8-11 gets partial credit)
    if len(password) >= 12:
        score += 3
    elif len(password) >= 8:
        score += 1
        advice.append("Increase length to at least 12 characters for a strong rating.")
    else:
        advice.append("Password is too short; use at least 12 characters (8+ minimum).")

    # 3. Character variety checks
    if re.search(r"[a-z]", password):
        score += 1
    else:
        advice.append("Add lowercase letters (a-z).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        advice.append("Add uppercase letters (A-Z).")

    if re.search(r"\d", password):
        score += 1
    else:
        advice.append("Add digits (0-9).")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 2
    else:
        advice.append("Add special characters (e.g., !, @, #, $, %).")

    # 4. Repeated character run check (3 or more identical characters in a row)
    if has_repeated_run(password, run_length=3):
        advice.append("Avoid repeating the same character 3 or more times in a row.")
    else:
        score += 1

    # Cap score between 0 and 10
    score = max(0, min(10, score))

    # Rating label (ensure common passwords don't accidentally look Strong)
    if password.lower() in COMMON_PASSWORDS or score <= 4:
        rating = "Weak"
    elif score <= 7:
        rating = "Medium"
    else:
        rating = "Strong"

    if not advice:
        advice.append("Great password! No improvements needed.")

    return score, rating, advice


def main() -> None:
    # Note: In some IDEs/notebooks, getpass may fall back or behave differently than a real terminal.
    password = getpass.getpass("Enter a password to check (input will be hidden): ")

    if not password:
        print("\nRating: Weak (Score: 0/10)")
        print("Advice:")
        print("- Password cannot be empty. Use at least 12 mixed characters.")
        return

    score, rating, advice = evaluate_password(password)

    # Never print or save `password` itself
    print(f"\nRating: {rating} (Score: {score}/10)")
    print("Advice:")
    for tip in advice:
        print(f"- {tip}")


if __name__ == "__main__":
    main()