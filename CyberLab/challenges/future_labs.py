"""
challenges/future_labs.py
==========================
Stub classes for future CyberLab challenge categories.

Architecture is intentionally left open: each class follows the same
interface as ZipChallengeGenerator so main.py can treat them uniformly
once they are implemented.

Add a new category by:
  1.  Subclass BaseChallengeGenerator
  2.  Implement .generate() → dict
  3.  Register in CHALLENGE_REGISTRY at the bottom of this file
  4.  Wire it into the main menu in main.py

NONE of these stubs contain any harmful or functional exploit code.
They exist purely to document the intended expansion path.
"""

from abc import ABC, abstractmethod


# ─────────────────────────────────────────────────────────────────────────────
# Abstract base — all generators must implement generate()
# ─────────────────────────────────────────────────────────────────────────────

class BaseChallengeGenerator(ABC):
    """
    Every challenge generator must implement this interface.

    Parameters
    ----------
    difficulty : str
        'Easy' | 'Medium' | 'Hard'
    """

    def __init__(self, difficulty: str = "Easy"):
        self.difficulty = difficulty

    @abstractmethod
    def generate(self) -> dict:
        """
        Generate a challenge, write any required files, and return
        a metadata dict with at minimum:
            id, title, category, difficulty, points,
            description, hints, tools, created_at
        """
        ...


# ─────────────────────────────────────────────────────────────────────────────
# Future category stubs
# ─────────────────────────────────────────────────────────────────────────────

class SQLInjectionLab(BaseChallengeGenerator):
    """
    [FUTURE]  Spin up a local SQLite database with a deliberately vulnerable
    login query.  Students run sqlmap or craft manual payloads to extract
    the flag stored in a hidden 'secrets' table.

    Planned features:
        • Randomly generated DB schema and flag
        • Configurable injection difficulty (basic, blind, time-based)
        • Local Flask micro-server for a realistic target (127.0.0.1 only)
        • Automatic teardown after challenge completion
    """

    def generate(self) -> dict:
        raise NotImplementedError(
            "SQL Injection Lab is coming in v2.0 — stay tuned!"
        )


class HashCrackingLab(BaseChallengeGenerator):
    """
    [FUTURE]  Generate MD5 / SHA-1 / bcrypt hashes of a hidden password.
    Students use hashcat or john to recover the plaintext.

    Planned features:
        • Multiple hash algorithm options
        • Wordlist (rockyou) and rule-based modes
        • Time-to-crack leaderboard to incentivise efficient attacks
        • Auto-generated /wordlists/ folder with curated sample lists
    """

    def generate(self) -> dict:
        raise NotImplementedError(
            "Hash Cracking Lab is coming in v2.0 — stay tuned!"
        )


class SteganographyLab(BaseChallengeGenerator):
    """
    [FUTURE]  Hide a flag inside a PNG/JPG using LSB steganography.
    Students use steghide, zsteg, or binwalk to extract it.

    Planned features:
        • Random carrier image selection from a local asset pool
        • Multiple hiding algorithms (LSB, DCT coefficient tweaking)
        • Misleading decoy strings embedded at other bit planes
        • Automated grading via flag hash comparison
    """

    def generate(self) -> dict:
        raise NotImplementedError(
            "Steganography Lab is coming in v2.0 — stay tuned!"
        )


class PacketAnalysisLab(BaseChallengeGenerator):
    """
    [FUTURE]  Produce a synthetic .pcap file (using Scapy writing only —
    no live capture) containing a flag hidden in TCP stream payloads.
    Students use Wireshark or tshark to find and reconstruct it.

    Planned features:
        • Pre-recorded synthetic traffic (no real network traffic)
        • HTTP, DNS, and ICMP covert-channel variants
        • Wireshark display-filter hints for beginners
        • Automated pcap generation via Scapy's PcapWriter
    """

    def generate(self) -> dict:
        raise NotImplementedError(
            "Packet Analysis Lab is coming in v2.0 — stay tuned!"
        )


# ─────────────────────────────────────────────────────────────────────────────
# Central registry — main.py discovers categories from here
# ─────────────────────────────────────────────────────────────────────────────

CHALLENGE_REGISTRY: dict[str, dict] = {
    # ── Currently available ────────────────────────────────────────────────
    "zip": {
        "label":       "ZIP Password Cracking",
        "module":      "challenges.zip_challenge",
        "class":       "ZipChallengeGenerator",
        "status":      "available",
        "description": "Crack AES-encrypted ZIP archives using brute-force tools.",
        "emoji":       "🔐",
    },

    # ── Coming soon ────────────────────────────────────────────────────────
    "sql": {
        "label":       "SQL Injection",
        "module":      "challenges.future_labs",
        "class":       "SQLInjectionLab",
        "status":      "coming_soon",
        "description": "Exploit vulnerable local SQL queries to extract hidden flags.",
        "emoji":       "🗄️",
    },
    "hash": {
        "label":       "Hash Cracking",
        "module":      "challenges.future_labs",
        "class":       "HashCrackingLab",
        "status":      "coming_soon",
        "description": "Recover plaintext passwords from MD5 / SHA / bcrypt hashes.",
        "emoji":       "🔑",
    },
    "stego": {
        "label":       "Steganography",
        "module":      "challenges.future_labs",
        "class":       "SteganographyLab",
        "status":      "coming_soon",
        "description": "Find flags hidden inside ordinary-looking image files.",
        "emoji":       "🖼️",
    },
    "pcap": {
        "label":       "Packet Analysis",
        "module":      "challenges.future_labs",
        "class":       "PacketAnalysisLab",
        "status":      "coming_soon",
        "description": "Dig through synthetic .pcap files to reconstruct secret data.",
        "emoji":       "📡",
    },
}
