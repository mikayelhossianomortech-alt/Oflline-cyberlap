"""
main.py
=======
CyberLab — Ethical Hacking Training Platform
Entry point and interactive menu loop.

Run with:
    python main.py

Requirements:
    pip install -r requirements.txt
"""

import os
import sys

from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.text import Text

# ── Internal imports ─────────────────────────────────────────────────────────
from challenges.zip_challenge import (
    ZipChallengeGenerator,
    load_challenge,
    list_challenges,
    validate_flag,
)
from challenges.future_labs import CHALLENGE_REGISTRY
from utils.display import (
    console,
    print_banner,
    print_challenge_card,
    print_scoreboard,
    print_success,
    print_error,
    print_info,
    print_warning,
    separator,
)
from utils.scoring import (
    load_user,
    award_points,
    already_solved,
    load_all_scores,
)

# ─────────────────────────────────────────────────────────────────────────────
# Session state  (simple in-memory; replaced by a DB in future versions)
# ─────────────────────────────────────────────────────────────────────────────

current_user: dict | None = None   # loaded profile dict
active_challenge: dict | None = None   # most recently generated challenge


# ─────────────────────────────────────────────────────────────────────────────
# Login / register
# ─────────────────────────────────────────────────────────────────────────────

def login() -> None:
    """
    Ask for a username and load (or create) the corresponding profile.
    No passwords are required here — this is a single-player local trainer.
    """
    global current_user

    separator()
    console.print(
        Panel(
            "[bold cyan]Welcome, hacker.[/bold cyan]\n"
            "Enter your callsign to continue.\n"
            "[dim](New callsigns are created automatically)[/dim]",
            title="[bold green]🔐  AUTHENTICATION[/]",
            border_style="green",
        )
    )

    while True:
        username = Prompt.ask("[bold yellow]Callsign").strip()
        if not username:
            print_warning("Callsign cannot be empty.")
            continue
        if not all(c.isalnum() or c in ("_", "-") for c in username):
            print_warning("Use only letters, digits, underscores, or hyphens.")
            continue
        break

    current_user = load_user(username)
    profile = current_user

    console.print(
        f"\n[bold green]Welcome back, [magenta]{profile['username']}[/]![/]\n"
        f"  Rank   : [cyan]{profile['rank']}[/]\n"
        f"  Points : [yellow]{profile['points']}[/]\n"
        f"  Solved : [green]{profile['solved']} challenges[/]\n"
    )


# ─────────────────────────────────────────────────────────────────────────────
# Menu handlers
# ─────────────────────────────────────────────────────────────────────────────

def menu_generate_challenge() -> None:
    """
    Prompt for difficulty, generate a new ZIP challenge, display the briefing.
    """
    global active_challenge

    separator()
    console.print(
        Panel(
            "[bold white]Choose a difficulty level for the new challenge.[/]",
            title="[bold green]🔧  GENERATE CHALLENGE[/]",
            border_style="green",
        )
    )

    difficulty = Prompt.ask(
        "[bold yellow]Difficulty",
        choices=["Easy", "Medium", "Hard"],
        default="Easy",
    )

    console.print(f"\n[cyan]Generating [bold]{difficulty}[/] ZIP challenge…[/]\n")

    gen = ZipChallengeGenerator(difficulty=difficulty)
    active_challenge = gen.generate()

    print_challenge_card(active_challenge)

    console.print(
        "\n[bold green]Next steps:[/]\n"
        "  1.  Copy the ZIP path shown above.\n"
        "  2.  Open a terminal and crack the password (see hints).\n"
        "  3.  Extract secret.txt and read the FLAG{{...}} inside.\n"
        "  4.  Return here and choose [bold magenta]Submit Flag[/] from the menu.\n"
    )


def menu_list_challenges() -> None:
    """List all previously generated challenges from disk."""
    separator()
    challenges = list_challenges()

    if not challenges:
        print_info("No challenges generated yet.  Use 'Generate Challenge' first.")
        return

    table = Table(
        title="📂  All Generated Challenges",
        box=box.ROUNDED,
        border_style="bright_blue",
        header_style="bold cyan",
    )
    table.add_column("ID",         style="magenta",     no_wrap=True)
    table.add_column("Title",      style="bold white",  width=28)
    table.add_column("Difficulty", style="yellow",      width=10)
    table.add_column("Points",     style="green",       width=7, justify="right")
    table.add_column("Status",     style="cyan",        width=12)

    solved_ids = {
        h["challenge_id"]
        for h in current_user.get("history", [])
    } if current_user else set()

    for c in challenges:
        cid    = c["id"]
        status = "[bold green]✅ Solved[/]" if cid in solved_ids else "[yellow]⏳ Unsolved[/]"
        table.add_row(
            cid,
            c.get("title", "—")[:28],
            c.get("difficulty", "—"),
            str(c.get("points", 0)),
            status,
        )

    console.print(table)


def menu_submit_flag() -> None:
    """
    Accept a flag submission, validate it against the stored hash,
    and award points if correct.
    """
    global current_user

    separator()

    # Determine which challenge to validate against
    challenges = list_challenges()
    if not challenges:
        print_warning("No challenges exist yet. Generate one first!")
        return

    # Show unsolved challenges for convenience
    solved_ids = {h["challenge_id"] for h in current_user.get("history", [])}
    unsolved = [c for c in challenges if c["id"] not in solved_ids]

    if not unsolved:
        print_success("You have solved all available challenges! 🎉")
        return

    console.print(
        Panel(
            "[white]Enter the Challenge ID and the FLAG you found inside secret.txt.[/]",
            title="[bold magenta]🚩  SUBMIT FLAG[/]",
            border_style="magenta",
        )
    )

    # Let user pick from unsolved, or type an ID manually
    console.print("\n[bold cyan]Unsolved challenges:[/]")
    for c in unsolved:
        console.print(f"  • [magenta]{c['id']}[/]  – {c['title']}  [{c['difficulty']}]")

    console.print()
    challenge_id = Prompt.ask("[bold yellow]Challenge ID").strip().upper()

    challenge = load_challenge(challenge_id)
    if not challenge:
        print_error(f"Challenge [bold]{challenge_id}[/] not found.")
        return

    if already_solved(current_user["username"], challenge_id):
        print_warning("You have already solved this challenge. No extra points.")
        return

    submitted_flag = Prompt.ask("[bold yellow]Your FLAG").strip()

    # Validate
    if validate_flag(challenge_id, submitted_flag):
        points = challenge["points"]
        current_user = award_points(
            current_user["username"], challenge_id, points
        )
        print_success(
            f"Correct flag! 🎉  You earned [bold yellow]{points}[/] points.\n"
            f"  New total : [yellow]{current_user['points']} pts[/]\n"
            f"  Rank      : [cyan]{current_user['rank']}[/]"
        )
    else:
        print_error(
            "Incorrect flag. Double-check you copied it exactly, "
            "including the FLAG{{...}} braces."
        )


def menu_view_profile() -> None:
    """Display the current player's profile and solve history."""
    separator()
    p = current_user

    history_rows = p.get("history", [])

    table = Table(
        title=f"👤  Profile — {p['username']}",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold cyan",
    )
    table.add_column("Challenge",  style="magenta",  no_wrap=True)
    table.add_column("Points",     style="green",    width=8, justify="right")
    table.add_column("Solved At",  style="dim white", width=26)

    for entry in history_rows:
        table.add_row(
            entry["challenge_id"],
            str(entry["points"]),
            entry["timestamp"],
        )

    console.print(
        Panel(
            f"[bold white]Callsign[/] : [magenta]{p['username']}[/]\n"
            f"[bold white]Rank    [/] : [cyan]{p['rank']}[/]\n"
            f"[bold white]Points  [/] : [yellow]{p['points']}[/]\n"
            f"[bold white]Solved  [/] : [green]{p['solved']} challenge(s)[/]",
            title="[bold cyan]📊  PLAYER STATS[/]",
            border_style="cyan",
        )
    )

    if history_rows:
        console.print(table)
    else:
        print_info("No challenges solved yet. Get cracking! 💪")


def menu_scoreboard() -> None:
    """Render the global scoreboard."""
    separator()
    scores = load_all_scores()
    if not scores:
        print_info("No players yet.  Be the first to score!")
        return
    print_scoreboard(scores)


def menu_coming_soon() -> None:
    """Show the roadmap of future challenge categories."""
    separator()

    table = Table(
        title="🗺  CyberLab Challenge Roadmap",
        box=box.DOUBLE_EDGE,
        border_style="bright_blue",
        header_style="bold cyan",
    )
    table.add_column("",           width=3)
    table.add_column("Category",   style="bold white",  width=24)
    table.add_column("Status",     style="yellow",      width=14)
    table.add_column("Description",style="dim white")

    for key, meta in CHALLENGE_REGISTRY.items():
        status_str = (
            "[bold green]Available[/]"
            if meta["status"] == "available"
            else "[yellow]Coming Soon[/]"
        )
        table.add_row(
            meta["emoji"],
            meta["label"],
            status_str,
            meta["description"],
        )

    console.print(table)


def menu_how_to_crack() -> None:
    """Quick-reference cracking guide for beginners."""
    separator()
    guide = (
        "[bold green]── How to Crack the ZIP Password ──────────────────────────[/]\n\n"
        "[bold cyan]Option 1 — fcrackzip (fastest for numeric passwords)[/]\n\n"
        "[white]  # Easy (4-digit): brute-force digits 0000-9999\n"
        "  fcrackzip -b -c 1 -l 4-4 -u challenge.zip\n\n"
        "  # Medium (5-6 digit):\n"
        "  fcrackzip -b -c 1 -l 5-6 -u challenge.zip\n\n"
        "  # Hard (7-8 digit):\n"
        "  fcrackzip -b -c 1 -l 7-8 -u challenge.zip\n\n"
        "  Flags explained:\n"
        "    -b        brute-force mode\n"
        "    -c 1      charset: digits only (1=digits, a=lowercase, A=all)\n"
        "    -l 4-4    length range (min-max)\n"
        "    -u        test each guess by trying to extract[/]\n\n"
        "[bold cyan]Option 2 — John the Ripper[/]\n\n"
        "[white]  # Step 1: convert ZIP to a john-readable hash file\n"
        "  zip2john challenge.zip > challenge.hash\n\n"
        "  # Step 2: crack it\n"
        "  john --format=pkzip challenge.hash\n\n"
        "  # Step 3: show the cracked password\n"
        "  john --show challenge.hash[/]\n\n"
        "[bold cyan]Extracting after you find the password[/]\n\n"
        "[white]  unzip -P <PASSWORD> challenge.zip\n"
        "  # or\n"
        "  7z x -p<PASSWORD> challenge.zip[/]\n\n"
        "[bold cyan]Installing the tools (Ubuntu / Debian)[/]\n\n"
        "[white]  sudo apt update\n"
        "  sudo apt install fcrackzip john unzip[/]\n"
    )
    console.print(
        Panel(guide, title="[bold green]📖  Cracking Guide[/]", border_style="green", padding=(1, 2))
    )


# ─────────────────────────────────────────────────────────────────────────────
# Main menu
# ─────────────────────────────────────────────────────────────────────────────

MENU_OPTIONS = [
    ("1", "Generate New Challenge",    menu_generate_challenge),
    ("2", "List All Challenges",       menu_list_challenges),
    ("3", "Submit Flag",               menu_submit_flag),
    ("4", "View My Profile",           menu_view_profile),
    ("5", "Scoreboard",                menu_scoreboard),
    ("6", "How to Crack ZIP (Guide)",  menu_how_to_crack),
    ("7", "Challenge Roadmap",         menu_coming_soon),
    ("0", "Exit",                      None),
]


def print_menu() -> None:
    """Render the main menu panel."""
    menu_text = Text()
    for key, label, _ in MENU_OPTIONS:
        if key == "0":
            menu_text.append(f"\n  [{key}]  {label}\n", style="bold red")
        else:
            menu_text.append(f"  [{key}]  {label}\n", style="bold white")

    console.print(
        Panel(
            menu_text,
            title=f"[bold green]  🖥  MAIN MENU  —  "
                  f"[magenta]{current_user['username']}[/]  "
                  f"[yellow]({current_user['points']} pts)[/]  "
                  f"[cyan]{current_user['rank']}[/][/]",
            border_style="green",
            padding=(1, 2),
        )
    )


def main() -> None:
    """Application entry-point: banner → login → menu loop."""
    print_banner()
    login()

    while True:
        separator()
        print_menu()

        choice = Prompt.ask(
            "[bold yellow]Choose an option",
            choices=[opt[0] for opt in MENU_OPTIONS],
            show_choices=False,
        )

        if choice == "0":
            console.print(
                "\n[bold green]Stay ethical. Keep learning. Good luck out there, hacker. 👾[/]\n"
            )
            sys.exit(0)

        for key, _, handler in MENU_OPTIONS:
            if key == choice and handler is not None:
                handler()
                break


# ─────────────────────────────────────────────────────────────────────────────
# Guard
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    main()
