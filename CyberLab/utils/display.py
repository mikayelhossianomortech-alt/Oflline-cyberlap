"""
utils/display.py
================
All Rich-based terminal UI helpers for CyberLab.
Keeps presentation logic in one place so main.py stays clean.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.align import Align
from rich.columns import Columns

# ── single shared Console instance used everywhere ──────────────────────────
console = Console()


# ─────────────────────────────────────────────────────────────────────────────
# BANNER
# ─────────────────────────────────────────────────────────────────────────────

BANNER = r"""
 ██████╗██╗   ██╗██████╗ ███████╗██████╗ ██╗      █████╗ ██████╗ 
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██║     ██╔══██╗██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝██║     ███████║██████╔╝
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗██║     ██╔══██║██╔══██╗
╚██████╗   ██║   ██████╔╝███████╗██║  ██║███████╗██║  ██║██████╔╝
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═════╝ 
"""


def print_banner() -> None:
    """Print the CyberLab ASCII-art banner with colour."""
    console.print(Text(BANNER, style="bold green"))
    console.print(
        Align.center(
            Text("[ Ethical Hacking Training Platform — v1.0.0 ]", style="bold cyan")
        )
    )
    console.print(
        Align.center(
            Text(
                "⚠  For educational purposes only — safe local environment  ⚠",
                style="bold yellow",
            )
        )
    )
    console.print()


# ─────────────────────────────────────────────────────────────────────────────
# CHALLENGE DISPLAY
# ─────────────────────────────────────────────────────────────────────────────

# Colour map keyed by difficulty string
_DIFF_COLOURS = {
    "Easy":   "bright_green",
    "Medium": "yellow",
    "Hard":   "bright_red",
}


def print_challenge_card(challenge: dict) -> None:
    """
    Render a full challenge info card.

    Parameters
    ----------
    challenge : dict
        Loaded challenge dict produced by ChallengeGenerator.
    """
    diff = challenge.get("difficulty", "Easy")
    colour = _DIFF_COLOURS.get(diff, "white")

    # ── header table ────────────────────────────────────────────────────────
    header = Table(box=box.SIMPLE, show_header=False, padding=(0, 1))
    header.add_column(style="bold cyan", no_wrap=True)
    header.add_column(style="white")

    header.add_row("Challenge ID",  f"[bold magenta]{challenge['id']}[/]")
    header.add_row("Title",         f"[bold white]{challenge['title']}[/]")
    header.add_row("Category",      f"[cyan]{challenge['category']}[/]")
    header.add_row("Difficulty",    f"[{colour}]{diff}[/]")
    header.add_row("Points",        f"[bold yellow]{challenge['points']} pts[/]")
    header.add_row("ZIP file",      f"[green]{challenge['zip_path']}[/]")

    console.print(
        Panel(
            header,
            title="[bold green]📂  CHALLENGE BRIEFING[/]",
            border_style="green",
            padding=(1, 2),
        )
    )

    # ── description ─────────────────────────────────────────────────────────
    console.print(
        Panel(
            challenge["description"],
            title="[bold cyan]📋  Mission Description[/]",
            border_style="cyan",
            padding=(1, 2),
        )
    )

    # ── hints ────────────────────────────────────────────────────────────────
    hints_text = Text()
    for i, hint in enumerate(challenge.get("hints", []), start=1):
        hints_text.append(f"  💡  Hint {i}: ", style="bold yellow")
        hints_text.append(f"{hint}\n", style="white")

    console.print(
        Panel(
            hints_text,
            title="[bold yellow]🔍  Hints[/]",
            border_style="yellow",
            padding=(1, 2),
        )
    )

    # ── tool suggestions ─────────────────────────────────────────────────────
    tools_text = Text()
    for tool, desc in challenge.get("tools", {}).items():
        tools_text.append(f"  🔧  {tool:<20}", style="bold green")
        tools_text.append(f"{desc}\n", style="dim white")

    console.print(
        Panel(
            tools_text,
            title="[bold green]🛠  Recommended Tools[/]",
            border_style="green",
            padding=(1, 2),
        )
    )


# ─────────────────────────────────────────────────────────────────────────────
# SCOREBOARD
# ─────────────────────────────────────────────────────────────────────────────

def print_scoreboard(scores: dict) -> None:
    """
    Render a coloured scoreboard table.

    Parameters
    ----------
    scores : dict
        {username: {points, solved, rank}} mapping.
    """
    table = Table(
        title="🏆  CyberLab Scoreboard",
        box=box.DOUBLE_EDGE,
        border_style="bright_blue",
        header_style="bold cyan",
    )
    table.add_column("#",          style="bold white",  width=4,  justify="right")
    table.add_column("Player",     style="bold yellow", width=20)
    table.add_column("Points",     style="bold green",  width=10, justify="right")
    table.add_column("Solved",     style="cyan",        width=8,  justify="right")
    table.add_column("Rank",       style="magenta",     width=12)

    # Sort by points descending
    ranked = sorted(scores.items(), key=lambda x: x[1]["points"], reverse=True)

    rank_symbols = {1: "🥇", 2: "🥈", 3: "🥉"}
    for pos, (name, data) in enumerate(ranked, start=1):
        symbol = rank_symbols.get(pos, str(pos))
        table.add_row(
            symbol,
            name,
            str(data.get("points", 0)),
            str(data.get("solved", 0)),
            data.get("rank", "Newbie"),
        )

    console.print(table)
    console.print()


# ─────────────────────────────────────────────────────────────────────────────
# MISC HELPERS
# ─────────────────────────────────────────────────────────────────────────────

def print_success(msg: str) -> None:
    """Green success panel."""
    console.print(Panel(f"[bold green]✅  {msg}[/]", border_style="green"))


def print_error(msg: str) -> None:
    """Red error panel."""
    console.print(Panel(f"[bold red]❌  {msg}[/]", border_style="red"))


def print_info(msg: str) -> None:
    """Cyan info line (no panel — keeps output tidy)."""
    console.print(f"[bold cyan]ℹ  {msg}[/]")


def print_warning(msg: str) -> None:
    """Yellow warning line."""
    console.print(f"[bold yellow]⚠  {msg}[/]")


def separator(colour: str = "bright_black") -> None:
    """Print a horizontal rule."""
    console.rule(style=colour)
