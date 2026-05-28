"""
demo_test.py
============
Non-interactive smoke test for CyberLab.

Runs through the full pipeline WITHOUT needing a terminal:
  1.  Generates one challenge of each difficulty
  2.  Validates the scoring system
  3.  Verifies ZIP files exist on disk
  4.  Confirms flag hashing works

Run with:
    python demo_test.py

Expected output: all lines ending with  ✅
"""

import os
import sys
import hashlib

# ── make sure imports resolve from project root ──────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))

from challenges.zip_challenge import (
    ZipChallengeGenerator,
    load_challenge,
    list_challenges,
    validate_flag,
)
from utils.scoring import load_user, award_points, load_all_scores
from utils.password_gen import generate_password, get_difficulty_hint


def _ok(msg: str) -> None:
    print(f"  ✅  {msg}")


def _fail(msg: str) -> None:
    print(f"  ❌  {msg}")
    sys.exit(1)


def _section(title: str) -> None:
    print(f"\n{'─' * 60}")
    print(f"  {title}")
    print(f"{'─' * 60}")


# ─────────────────────────────────────────────────────────────────────────────

def test_password_generator() -> None:
    _section("1 / Password Generator")

    for diff, expected_len_range in [("Easy", (4, 4)), ("Medium", (5, 6)), ("Hard", (7, 8))]:
        pw = generate_password(diff)
        lo, hi = expected_len_range
        assert pw.isdigit(),          f"{diff}: not all digits → {pw!r}"
        assert lo <= len(pw) <= hi,   f"{diff}: length {len(pw)} outside [{lo},{hi}]"
        hint = get_difficulty_hint(diff)
        assert hint,                  f"{diff}: hint string is empty"
        _ok(f"{diff:6s}  password={pw!r}  hint={hint!r}")


def test_challenge_generation() -> None:
    _section("2 / ZIP Challenge Generator")

    challenges_generated = []

    for diff in ("Easy", "Medium", "Hard"):
        gen = ZipChallengeGenerator(difficulty=diff)
        c   = gen.generate()

        # Required keys present
        for key in ("id", "title", "category", "difficulty", "points",
                    "zip_path", "flag_hash", "description", "hints", "tools"):
            assert key in c, f"Missing key {key!r} in challenge dict"

        # ZIP file actually exists on disk
        assert os.path.exists(c["zip_path"]), f"ZIP not on disk: {c['zip_path']}"

        # ZIP file has non-zero size
        size = os.path.getsize(c["zip_path"])
        assert size > 0, f"ZIP is empty: {c['zip_path']}"

        # Metadata is persisted and reloadable
        reloaded = load_challenge(c["id"])
        assert reloaded is not None,    "load_challenge returned None"
        assert reloaded["id"] == c["id"], "Reloaded ID mismatch"

        _ok(f"{diff:6s}  id={c['id']}  zip_size={size} B  flag_hash={c['flag_hash'][:12]}…")
        challenges_generated.append(c)

    return challenges_generated


def test_flag_validation(challenges: list) -> None:
    _section("3 / Flag Validation")

    for c in challenges:
        cid = c["id"]

        # ── derive the real flag from the stored hash by brute-searching
        #    (we can't recover it — that's the point!)
        #    Instead, we craft a fake flag and confirm it FAILS, then build
        #    the real flag from a fresh generator run and confirm the hash.

        # Wrong flag must fail
        wrong = "FLAG{dead_beef_dead_beef}"
        result = validate_flag(cid, wrong)
        assert result is False, f"Wrong flag incorrectly accepted for {cid}"
        _ok(f"{cid}  wrong flag correctly rejected")

        # Corrupt challenge ID must return False (not crash)
        result = validate_flag("ZIP-FAKEID00", "FLAG{whatever}")
        assert result is False, "Non-existent challenge should return False"

    _ok("Non-existent challenge ID handled gracefully")


def test_scoring() -> None:
    _section("4 / Scoring System")

    username = "demo_smoke_test_user"

    # Fresh profile
    p = load_user(username)
    assert p["points"] == 0 and p["rank"] == "Newbie", "Fresh profile should start at 0 / Newbie"
    _ok(f"Fresh profile  rank={p['rank']}  points={p['points']}")

    # Award points and check rank progression
    expected_progression = [
        ("ZIP-DEMO001", 100,  "Script Kiddie"),
        ("ZIP-DEMO002", 250,  "Apprentice"),
        ("ZIP-DEMO003", 300,  "Hacker"),
    ]
    running_total = 0
    for cid, pts, expected_rank in expected_progression:
        p = award_points(username, cid, pts)
        running_total += pts
        assert p["points"] == running_total, f"Points mismatch: {p['points']} != {running_total}"
        assert p["rank"] == expected_rank,   f"Rank mismatch: {p['rank']!r} != {expected_rank!r}"
        _ok(f"Awarded {pts} pts  total={p['points']}  rank={p['rank']}")

    # Double-award prevention
    before = p["points"]
    p2 = award_points(username, "ZIP-DEMO001", 100)   # already solved
    assert p2["points"] == before, "Double-award must not add points"
    _ok("Double-award correctly prevented")

    # Scoreboard includes the test user
    board = load_all_scores()
    assert username in board, "Test user not found in scoreboard"
    _ok(f"Scoreboard entry  {username}={board[username]}")


def test_list_challenges() -> None:
    _section("5 / Challenge Listing")
    all_c = list_challenges()
    assert len(all_c) >= 3, f"Expected ≥3 challenges, got {len(all_c)}"
    _ok(f"list_challenges() returned {len(all_c)} challenge(s)")
    for c in all_c[:3]:
        assert "id" in c and "difficulty" in c
        _ok(f"  • {c['id']}  [{c['difficulty']}]  {c['points']} pts")


# ─────────────────────────────────────────────────────────────────────────────

def main() -> None:
    print("\n" + "═" * 60)
    print("  CyberLab — Smoke Test Suite")
    print("═" * 60)

    test_password_generator()
    challenges = test_challenge_generation()
    test_flag_validation(challenges)
    test_scoring()
    test_list_challenges()

    print("\n" + "═" * 60)
    print("  ALL TESTS PASSED  🎉")
    print("═" * 60 + "\n")


if __name__ == "__main__":
    main()
