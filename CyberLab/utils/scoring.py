"""
utils/scoring.py
================
Scoring system for CyberLab.

Points are awarded when a user correctly submits the flag found inside a
cracked ZIP archive.  Rank titles are updated automatically based on total
accumulated points.
"""

import json
import os
from datetime import datetime, timezone

# ─────────────────────────────────────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────────────────────────────────────

USERS_DIR = os.path.join(os.path.dirname(__file__), "..", "users")

# Rank ladder: (min_points_required, rank_title)
RANKS = [
    (0,    "Newbie"),
    (100,  "Script Kiddie"),
    (300,  "Apprentice"),
    (600,  "Hacker"),
    (1000, "Elite Hacker"),
    (2000, "Cyber Ninja"),
    (5000, "Legend"),
]


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def _user_file(username: str) -> str:
    """Return the JSON file path for a given username."""
    os.makedirs(USERS_DIR, exist_ok=True)
    safe = "".join(c for c in username if c.isalnum() or c in ("_", "-"))
    return os.path.join(USERS_DIR, f"{safe}.json")


def _calculate_rank(points: int) -> str:
    """Return the rank title for the given points total."""
    rank = "Newbie"
    for threshold, title in RANKS:
        if points >= threshold:
            rank = title
        else:
            break
    return rank


# ─────────────────────────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────────────────────────

def load_user(username: str) -> dict:
    """
    Load (or create) a user profile from disk.

    Parameters
    ----------
    username : str
        Player name (alphanumeric + underscores/hyphens).

    Returns
    -------
    dict
        User profile with keys: username, points, solved, rank, history.
    """
    path = _user_file(username)
    if os.path.exists(path):
        with open(path, "r") as fh:
            return json.load(fh)

    # First-time player — create a fresh profile
    profile = {
        "username": username,
        "points":   0,
        "solved":   0,
        "rank":     "Newbie",
        "history":  [],          # list of {challenge_id, points, timestamp}
    }
    save_user(profile)
    return profile


def save_user(profile: dict) -> None:
    """
    Persist a user profile to disk.

    Parameters
    ----------
    profile : dict
        Profile dict as returned by load_user / award_points.
    """
    path = _user_file(profile["username"])
    os.makedirs(USERS_DIR, exist_ok=True)
    with open(path, "w") as fh:
        json.dump(profile, fh, indent=2)


def award_points(username: str, challenge_id: str, points: int) -> dict:
    """
    Award points to a player for solving a challenge.

    Prevents double-scoring the same challenge_id.

    Parameters
    ----------
    username     : str   Player name.
    challenge_id : str   Unique challenge identifier.
    points       : int   Points value of the challenge.

    Returns
    -------
    dict
        Updated profile dict.
    """
    profile = load_user(username)

    # Guard: don't award the same challenge twice
    already_solved = any(
        h["challenge_id"] == challenge_id for h in profile["history"]
    )
    if already_solved:
        return profile   # caller should check and show a "already solved" msg

    profile["points"] += points
    profile["solved"] += 1
    profile["rank"]    = _calculate_rank(profile["points"])
    profile["history"].append(
        {
            "challenge_id": challenge_id,
            "points":       points,
            "timestamp":    datetime.now(timezone.utc).isoformat(),
        }
    )
    save_user(profile)
    return profile


def already_solved(username: str, challenge_id: str) -> bool:
    """Return True if the user has already solved this challenge."""
    profile = load_user(username)
    return any(h["challenge_id"] == challenge_id for h in profile["history"])


def load_all_scores() -> dict:
    """
    Load every user profile and return a scoreboard dict.

    Returns
    -------
    dict
        {username: {points, solved, rank}} mapping.
    """
    os.makedirs(USERS_DIR, exist_ok=True)
    board = {}
    for fname in os.listdir(USERS_DIR):
        if fname.endswith(".json"):
            fpath = os.path.join(USERS_DIR, fname)
            try:
                with open(fpath, "r") as fh:
                    p = json.load(fh)
                board[p["username"]] = {
                    "points": p.get("points", 0),
                    "solved": p.get("solved", 0),
                    "rank":   p.get("rank", "Newbie"),
                }
            except (json.JSONDecodeError, KeyError):
                pass   # skip corrupted profiles silently
    return board
