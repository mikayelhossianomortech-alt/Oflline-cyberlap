"""
utils/password_gen.py
=====================
Generates random numeric passwords for the ZIP challenge files.

Why numeric only?
  • Keeps the brute-force time short enough to be educational (fcrackzip
    exhausts 4-digit space in milliseconds, 6-digit in a few seconds).
  • Students can observe in real-time how password length affects crack time.
"""

import random
import string
import secrets


# ─────────────────────────────────────────────────────────────────────────────
# Difficulty → password character-set & length configuration
# ─────────────────────────────────────────────────────────────────────────────

DIFFICULTY_CONFIG = {
    "Easy": {
        "charset":    string.digits,          # 0-9 only
        "min_length": 4,
        "max_length": 4,
        "description": "4-digit numeric PIN (10 000 combinations)",
    },
    "Medium": {
        "charset":    string.digits,
        "min_length": 5,
        "max_length": 6,
        "description": "5-6 digit numeric password (up to 1 000 000 combinations)",
    },
    "Hard": {
        "charset":    string.digits,
        "min_length": 7,
        "max_length": 8,
        "description": "7-8 digit numeric password (up to 100 000 000 combinations)",
    },
}


def generate_password(difficulty: str = "Easy") -> str:
    """
    Generate a random numeric password whose length is determined by difficulty.

    Parameters
    ----------
    difficulty : str
        One of 'Easy', 'Medium', 'Hard'.

    Returns
    -------
    str
        The generated password (digits only).

    Examples
    --------
    >>> pw = generate_password("Easy")
    >>> len(pw) == 4 and pw.isdigit()
    True
    """
    config = DIFFICULTY_CONFIG.get(difficulty, DIFFICULTY_CONFIG["Easy"])

    # Pick a random length within the allowed range
    length = random.randint(config["min_length"], config["max_length"])

    # Use secrets for cryptographically random choice (good habit even for CTFs)
    charset = config["charset"]
    password = "".join(secrets.choice(charset) for _ in range(length))

    return password


def get_difficulty_hint(difficulty: str) -> str:
    """
    Return a human-readable hint about the password search space.

    Parameters
    ----------
    difficulty : str
        One of 'Easy', 'Medium', 'Hard'.

    Returns
    -------
    str
        Description string (shown in challenge hints).
    """
    config = DIFFICULTY_CONFIG.get(difficulty, DIFFICULTY_CONFIG["Easy"])
    return config["description"]
