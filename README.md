<div align="center">

```
 ██████╗██╗   ██╗██████╗ ███████╗██████╗ ██╗      █████╗ ██████╗ 
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██║     ██╔══██╗██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝██║     ███████║██████╔╝
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗██║     ██╔══██║██╔══██╗
╚██████╗   ██║   ██████╔╝███████╗██║  ██║███████╗██║  ██║██████╔╝
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═════╝
```

# 🔐 CyberLab — Ethical Hacking Training Platform

**A terminal-based, CTF-style cybersecurity training program built in Python.**  
Crack challenges. Earn points. Level up your rank. Stay ethical.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey?style=flat-square)]()
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-orange?style=flat-square)]()

</div>

---

## 📖 What is CyberLab?

**CyberLab** is an open-source, terminal-based cybersecurity training platform built entirely in Python.
It generates CTF-style *(Capture The Flag)* password-cracking challenges locally —
no internet connection, no remote servers, no risk.

Students crack AES-256 encrypted ZIP archives using real industry tools like `fcrackzip` and
`John the Ripper`, then submit the discovered flags to earn points and climb the rank ladder
from *Newbie* all the way to *Legend*.

### Who is this for?

- 🎓 Students learning ethical hacking for the first time
- 🔁 CTF beginners who want a safe local practice environment
- 👩‍🏫 Teachers running cybersecurity workshops
- 🧑‍💻 Developers who want to understand password security from the inside

> ⚠️ **For educational purposes only.**
> All challenges run 100% locally. No network attacks. No malware. No real systems involved.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 **ZIP Cracking Challenges** | Auto-generates AES-256 encrypted ZIPs with hidden CTF flags |
| 🎲 **Randomised Everything** | Unique challenge ID, flag, lore story, and password every run |
| 🎯 **3 Difficulty Levels** | Easy (4-digit) · Medium (5–6 digit) · Hard (7–8 digit) |
| 🏆 **Scoring System** | Points per challenge + automatic rank progression |
| 📊 **Leaderboard** | Multi-player scoreboard persisted locally in JSON |
| 🖥️ **Hacker-style UI** | Coloured terminal interface powered by the `rich` library |
| 🔒 **Security by Design** | Password is **never** stored — only a SHA-256 hash of the flag |
| 🗺️ **Future-ready Architecture** | Pluggable stub system for SQL, hash cracking, stego, pcap labs |
| 🧪 **Full Test Suite** | Smoke-test script (`demo_test.py`) with 17 automated checks |

---

## 📸 Preview

```
╔══════════════════════════════════════════════════════════════════╗
║                    📂  CHALLENGE BRIEFING                        ║
╠══════════════════════════════════════════════════════════════════╣
║  Challenge ID  :  ZIP-A1B2C3D4                                   ║
║  Title         :  Intercepted Military Transmission              ║
║  Category      :  Password Cracking — ZIP                        ║
║  Difficulty    :  Easy                                           ║
║  Points        :  100 pts                                        ║
║  ZIP file      :  /generated/ZIP-A1B2C3D4.zip                   ║
╠══════════════════════════════════════════════════════════════════╣
║                    📋  Mission Description                       ║
╠══════════════════════════════════════════════════════════════════╣
║  A secret military dispatch was intercepted during               ║
║  Operation Nightfall. Recover the flag buried inside.            ║
╠══════════════════════════════════════════════════════════════════╣
║                    🔍  Hints                                     ║
╠══════════════════════════════════════════════════════════════════╣
║  💡 Hint 1: The password is numeric only — 4-digit PIN           ║
║  💡 Hint 2: fcrackzip -b -c 1 -l 4-4 -u file.zip               ║
║  💡 Hint 3: zip2john file.zip > h.hash && john h.hash            ║
║  💡 Hint 4: Flag format is FLAG{xxxx_xxxx_xxxx_xxxx}             ║
╠══════════════════════════════════════════════════════════════════╣
║                    🛠  Recommended Tools                         ║
╠══════════════════════════════════════════════════════════════════╣
║  🔧 fcrackzip    Fast ZIP brute-forcer                           ║
║  🔧 john         John the Ripper — zip2john + john               ║
║  🔧 unzip        Standard extraction after cracking              ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## 📁 Project Structure

```
CyberLab/
│
├── main.py                      ← Entry point — run this
├── requirements.txt             ← Python dependencies (rich, pyzipper)
├── demo_test.py                 ← Non-interactive smoke test suite (17 checks)
├── README.md                    ← You are here
├── .gitignore
│
├── challenges/
│   ├── __init__.py
│   ├── zip_challenge.py         ← ZipChallengeGenerator class + flag validator
│   └── future_labs.py           ← Stubs: SQL injection, hash cracking, stego, pcap
│
├── generated/
│   ├── ZIP-XXXXXXXX.zip         ← Generated challenge archives  ← crack these!
│   └── metadata/
│       └── ZIP-XXXXXXXX.json    ← Challenge metadata (no passwords inside)
│
├── users/
│   └── <callsign>.json          ← Player profiles, points, solve history
│
└── utils/
    ├── __init__.py
    ├── display.py               ← All Rich terminal UI (banner, cards, tables)
    ├── password_gen.py          ← Random numeric password generator by difficulty
    └── scoring.py               ← Points, ranks, scoreboard, JSON persistence
```

---

## ⚙️ Requirements

### Python Packages

| Package | Min Version | Purpose |
|---|---|---|
| [`rich`](https://github.com/Textualize/rich) | 13.7.0 | Coloured terminal UI — tables, panels, prompts |
| [`pyzipper`](https://github.com/danifus/pyzipper) | 0.3.6 | AES-256 encrypted ZIP creation |

### System Tools *(for cracking the challenges)*

| Tool | Purpose | Install |
|---|---|---|
| `fcrackzip` | Fast ZIP brute-forcer | `sudo apt install fcrackzip` |
| `john` | John the Ripper password cracker | `sudo apt install john` |
| `unzip` | Extract ZIP after cracking | `sudo apt install unzip` |

---

## 🚀 Installation

### 1 — Clone the repository

```bash
git clone https://github.com/yourname/CyberLab.git
cd CyberLab
```

### 2 — Create a virtual environment *(recommended)*

```bash
# Linux / macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3 — Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4 — Install cracking tools

**Ubuntu / Debian / Kali Linux:**

```bash
sudo apt update && sudo apt install fcrackzip john unzip -y
```

**macOS (Homebrew):**

```bash
brew install fcrackzip john-jumbo
```

**Windows:**
- [fcrackzip for Windows](http://www.whitsoftdev.com/fcrackzip/) — add to `PATH`
- [John the Ripper](https://www.openwall.com/john/k/john-1.9.0-jumbo-1-win64.zip) — add to `PATH`

---

## ▶️ Running CyberLab

```bash
python main.py
```

You will see the CyberLab ASCII banner and be asked for a **callsign** (your player name).
New callsigns are created automatically — no registration or password required.

### Running the test suite

```bash
python demo_test.py
```

All 17 checks should end with `✅`. The suite validates the password generator,
ZIP challenge creation, flag hashing, scoring system, and challenge listing —
all without needing a terminal.

---

## 🎮 Menu Reference

```
  [1]  Generate New Challenge     ← Pick difficulty → ZIP file appears in /generated
  [2]  List All Challenges        ← All generated challenges + your solve status
  [3]  Submit Flag                ← Paste FLAG{...} to earn points
  [4]  View My Profile            ← Your points, rank, and full solve history
  [5]  Scoreboard                 ← Global leaderboard across all players
  [6]  How to Crack ZIP (Guide)   ← In-app reference for fcrackzip and John
  [7]  Challenge Roadmap          ← Upcoming lab categories

  [0]  Exit
```

---

## 🔐 Full ZIP Cracking Walkthrough

### Step 1 — Generate a challenge

In CyberLab, press `1` and choose a difficulty:

| Difficulty | Password | Search Space | Crack Time (approx.) |
|---|---|---|---|
| 🟢 Easy | 4-digit numeric PIN | 10,000 | < 1 second |
| 🟡 Medium | 5–6 digit numeric | up to 1,000,000 | 1–30 seconds |
| 🔴 Hard | 7–8 digit numeric | up to 100,000,000 | minutes |

The app creates `generated/ZIP-A1B2C3D4.zip` and displays the full challenge card.

---

### Step 2 — Crack the password

Open a **second terminal** in the CyberLab directory.

#### Method A — fcrackzip *(fastest for numeric passwords)*

```bash
# Easy  — 4-digit
fcrackzip -b -c 1 -l 4-4 -u generated/ZIP-A1B2C3D4.zip

# Medium — 5 or 6 digit
fcrackzip -b -c 1 -l 5-6 -u generated/ZIP-A1B2C3D4.zip

# Hard  — 7 or 8 digit
fcrackzip -b -c 1 -l 7-8 -u generated/ZIP-A1B2C3D4.zip
```

| Flag | Meaning |
|---|---|
| `-b` | Brute-force mode |
| `-c 1` | Charset: digits only (`1` = 0–9) |
| `-l 4-4` | Password length range (min–max) |
| `-u` | Verify each candidate by attempting extraction |

Sample output:

```
PASSWORD FOUND!!!!: pw == 3472
```

#### Method B — John the Ripper

```bash
# 1. Extract a crackable hash from the ZIP
zip2john generated/ZIP-A1B2C3D4.zip > challenge.hash

# 2. Crack it
john --format=pkzip challenge.hash

# 3. Display the recovered password
john --show challenge.hash
```

---

### Step 3 — Extract the secret file

```bash
unzip -P 3472 generated/ZIP-A1B2C3D4.zip
cat secret.txt
```

Example output:

```
============================================================
  CLASSIFIED — INTERCEPTED MILITARY TRANSMISSION
============================================================

A secret military dispatch was intercepted during Operation
Nightfall. Intelligence suggests the transmission contains
coordinates and an authentication token.

============================================================
  >> AUTHENTICATION TOKEN (submit this to claim points):

     FLAG{a3f2_1b9c_4d7e_8f01}

============================================================
  Generated by CyberLab  |  For training use only
============================================================
```

---

### Step 4 — Submit the flag in CyberLab

Back in the CyberLab menu, press `3`:

```
Challenge ID  :  ZIP-A1B2C3D4
Your FLAG     :  FLAG{a3f2_1b9c_4d7e_8f01}

✅  Correct flag! You earned 100 points.
    New total : 100 pts
    Rank      : Script Kiddie
```

---

## 🏆 Scoring & Ranks

### Points per challenge

| Difficulty | Points |
|---|---|
| 🟢 Easy | 100 |
| 🟡 Medium | 250 |
| 🔴 Hard | 500 |

### Rank ladder

| Rank | Points Required |
|---|---|
| 🔰 Newbie | 0 |
| 💻 Script Kiddie | 100 |
| 🎓 Apprentice | 300 |
| 🕵️ Hacker | 600 |
| ⚡ Elite Hacker | 1,000 |
| 🥷 Cyber Ninja | 2,000 |
| 👑 Legend | 5,000 |

> Each challenge can only be solved once per player — no double points.

---

## 🗺️ Roadmap

| # | Category | Status | Description |
|---|---|---|---|
| 1 | 🔐 ZIP Password Cracking | ✅ **v1.0** | Crack AES-256 ZIPs with fcrackzip / John |
| 2 | 🗄️ SQL Injection Lab | 🔜 v2.0 | Attack a vulnerable local SQLite login form |
| 3 | 🔑 Hash Cracking | 🔜 v2.0 | Recover plaintexts from MD5 / SHA-1 / bcrypt hashes |
| 4 | 🖼️ Steganography | 🔜 v2.0 | Find flags hidden inside ordinary image files |
| 5 | 📡 Packet Analysis | 🔜 v2.0 | Extract secrets from synthetic `.pcap` files |

Want to build one of these? See [Contributing](#-contributing).

---

## 🏗️ Architecture & Design Decisions

### Security by design

| Decision | Reason |
|---|---|
| Password never written to disk | Students must actually crack the file — no shortcuts |
| Only SHA-256 hash of flag stored | Enables answer validation without exposing the plaintext |
| `secrets.choice()` used for all generation | Cryptographically random — models good practice |
| `pyzipper.writestr()` for ZIP content | No plaintext temp files ever touch disk |
| Double-award prevention in scoring | History list checked before any points are applied |

### Pluggable challenge system

All generators inherit from `BaseChallengeGenerator` (in `future_labs.py`):

```python
class BaseChallengeGenerator(ABC):
    def __init__(self, difficulty: str = "Easy"): ...

    @abstractmethod
    def generate(self) -> dict: ...
```

Adding a new challenge category:
1. Subclass `BaseChallengeGenerator`
2. Implement `.generate() → dict`
3. Register it in `CHALLENGE_REGISTRY` in `future_labs.py`
4. Wire it into the menu in `main.py`

---

## 🤝 Contributing

Contributions are very welcome! Here's how to get started:

```bash
# 1. Fork the repo and clone your fork
git clone https://github.com/yourname/CyberLab.git

# 2. Create a feature branch
git checkout -b feature/hash-cracking-lab

# 3. Make your changes and run the smoke tests
python demo_test.py

# 4. Commit and push
git commit -m "feat: add hash cracking lab"
git push origin feature/hash-cracking-lab

# 5. Open a Pull Request — describe what you built and why
```

### Good first contributions

- 🔑 Implement one of the roadmap labs in `future_labs.py`
- 🎨 Add new colour themes or UI improvements to `utils/display.py`
- 📝 Add more lore story templates to `zip_challenge.py`
- 🌍 Add translations / localisation support
- 🧪 Expand the test suite in `demo_test.py`

---

## ❓ FAQ

**Q: Does this require an internet connection?**  
No. CyberLab is 100% offline. All challenge files are generated locally.

**Q: Is the password stored anywhere on disk?**  
Never. The password exists only in memory during ZIP creation, then is immediately discarded.
Only a SHA-256 hash of the flag is saved to the metadata JSON — which cannot be reversed.

**Q: Can I use this on Windows?**  
Yes. The Python app runs on Windows. You'll need Windows-compatible builds of `fcrackzip`
and John the Ripper for the cracking step (links in [Installation](#-installation)).

**Q: How do I reset my score?**  
Delete your profile file: `users/<your-callsign>.json`

**Q: fcrackzip is too slow on Hard difficulty.**  
Expected — Hard has up to 100 million combinations. Use John the Ripper with
`--incremental=Digits`, which is significantly faster for long numeric passwords.

**Q: Can multiple players share one CyberLab installation?**  
Yes — each player uses a different callsign. All profiles are stored separately
in `users/<callsign>.json`. Challenges are shared; scores are per-player.

**Q: The ZIP extraction fails even with the correct password.**  
CyberLab uses AES-256 encryption (WinZip-style). Make sure your `unzip` version
supports it, or use `7z x -p<password> file.zip` which handles AES reliably.

---

## 🛡️ Ethics & Legal Notice

- All challenges run **locally on your machine** — no outbound network traffic, no external servers.
- This tool is built for **learning and security awareness**. Understanding how weak passwords
  are attacked helps you build better defences and choose stronger credentials.
- **Do not** apply any technique learned here to systems you do not own or have explicit
  written permission to test. Unauthorised access to computer systems is illegal in most
  jurisdictions worldwide.
- The authors accept no responsibility for misuse of this software.

---

## 📄 License

```
MIT License — Copyright (c) 2024 CyberLab Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
```

---

## 🙏 Acknowledgements

- [Rich](https://github.com/Textualize/rich) — beautiful terminal formatting made easy
- [pyzipper](https://github.com/danifus/pyzipper) — AES-256 ZIP encryption in Python
- [fcrackzip](http://oldhome.schmorp.de/marc/fcrackzip.html) — fast ZIP password brute-forcer
- [John the Ripper](https://www.openwall.com/john/) — legendary open-source password cracker
- The global CTF community for years of creative, inspiring challenges

---

<div align="center">

**Made with ❤️ for the cybersecurity learning community**

⭐ **Star this repo if it helped you learn something new!** ⭐

</div>
