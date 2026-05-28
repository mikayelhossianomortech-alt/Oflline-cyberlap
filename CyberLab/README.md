# 🔐 CyberLab — Ethical Hacking Training Platform

> A terminal-based, CTF-style cybersecurity training program for beginners.  
> **100 % local. No network attacks. No malware. Safe educational environment.**

---

## 📁 Project Structure

```
CyberLab/
├── main.py                        # Entry point — run this
├── requirements.txt               # Python dependencies
│
├── challenges/
│   ├── __init__.py
│   ├── zip_challenge.py           # ZIP password-cracking challenge generator
│   └── future_labs.py             # Stubs for SQL, hash, stego, pcap labs
│
├── generated/
│   ├── *.zip                      # Generated challenge ZIP files (crack these!)
│   └── metadata/
│       └── *.json                 # Challenge metadata (no passwords stored)
│
├── users/
│   └── <callsign>.json            # Player profiles & scores
│
└── utils/
    ├── __init__.py
    ├── display.py                 # Rich terminal UI helpers
    ├── password_gen.py            # Random numeric password generator
    └── scoring.py                 # Points, ranks, leaderboard
```

---

## ⚙️ Requirements

| Requirement | Version |
|---|---|
| Python | 3.10 + |
| pip packages | `rich`, `pyzipper` |
| External tools | `fcrackzip`, `john` (for cracking challenges) |

---

## 🚀 Installation

### 1 — Clone / download the project

```bash
git clone https://github.com/yourname/CyberLab.git
cd CyberLab
```

### 2 — Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3 — Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4 — Install cracking tools (Linux / Debian / Ubuntu)

```bash
sudo apt update
sudo apt install fcrackzip john unzip
```

macOS (via Homebrew):

```bash
brew install fcrackzip john-jumbo
```

---

## ▶️ Running the Program

```bash
python main.py
```

You will be greeted by the CyberLab banner and asked for a **callsign** (username).  
New callsigns are created automatically — no registration needed.

---

## 🎮 Menu Options

| Option | Description |
|---|---|
| **1** Generate New Challenge | Pick Easy / Medium / Hard and generate a ZIP challenge |
| **2** List All Challenges | See every generated challenge and your solve status |
| **3** Submit Flag | Enter the FLAG you found to claim points |
| **4** View My Profile | See your rank, points, and solve history |
| **5** Scoreboard | Global leaderboard across all players |
| **6** How to Crack ZIP | Quick-reference guide for fcrackzip and John |
| **7** Challenge Roadmap | Preview of upcoming challenge categories |

---

## 🔐 Testing the ZIP Cracking Challenge

### Step 1 — Generate a challenge

```
[1] Generate New Challenge
Difficulty: Easy
```

Note the ZIP file path shown in the challenge card, e.g.:
```
/path/to/CyberLab/generated/ZIP-A1B2C3D4.zip
```

---

### Step 2 — Crack the password

**Method A — fcrackzip (fastest)**

```bash
# Easy (4-digit numeric)
fcrackzip -b -c 1 -l 4-4 -u generated/ZIP-A1B2C3D4.zip

# Medium (5-6 digit)
fcrackzip -b -c 1 -l 5-6 -u generated/ZIP-A1B2C3D4.zip

# Hard (7-8 digit)
fcrackzip -b -c 1 -l 7-8 -u generated/ZIP-A1B2C3D4.zip
```

Flags explained:

| Flag | Meaning |
|---|---|
| `-b` | Brute-force mode |
| `-c 1` | Charset: digits only (`1` = 0-9) |
| `-l 4-4` | Password length range (min-max) |
| `-u` | Verify each guess by attempting extraction |

**Method B — John the Ripper**

```bash
# Convert ZIP to a crackable hash file
zip2john generated/ZIP-A1B2C3D4.zip > challenge.hash

# Crack it
john --format=pkzip challenge.hash

# Show the recovered password
john --show challenge.hash
```

---

### Step 3 — Extract the secret file

```bash
unzip -P <PASSWORD> generated/ZIP-A1B2C3D4.zip
cat secret.txt
```

You will see something like:

```
============================================================
  CLASSIFIED — INTERCEPTED MILITARY TRANSMISSION
============================================================

A secret military dispatch was intercepted during Operation Nightfall.
...

  >> AUTHENTICATION TOKEN (submit this to claim points):

     FLAG{a3f2_1b9c_4d7e_8f01}

============================================================
```

---

### Step 4 — Submit the flag in CyberLab

```
[3] Submit Flag
Challenge ID: ZIP-A1B2C3D4
Your FLAG:    FLAG{a3f2_1b9c_4d7e_8f01}
```

✅ Points are awarded and your rank updates automatically.

---

## 🏆 Scoring & Ranks

| Difficulty | Points |
|---|---|
| Easy | 100 |
| Medium | 250 |
| Hard | 500 |

| Rank | Points Required |
|---|---|
| Newbie | 0 |
| Script Kiddie | 100 |
| Apprentice | 300 |
| Hacker | 600 |
| Elite Hacker | 1 000 |
| Cyber Ninja | 2 000 |
| Legend | 5 000 |

---

## 🗺️ Roadmap

| Category | Status |
|---|---|
| 🔐 ZIP Password Cracking | ✅ Available |
| 🗄️ SQL Injection Lab | 🔜 v2.0 |
| 🔑 Hash Cracking (MD5 / bcrypt) | 🔜 v2.0 |
| 🖼️ Steganography | 🔜 v2.0 |
| 📡 Packet Analysis (.pcap) | 🔜 v2.0 |

---

## 🛡️ Ethics & Safety

- All challenges run **100 % locally** — no network connections, no external servers.
- Passwords are **never stored** on disk. Only a SHA-256 hash of the flag is saved.
- This tool is designed for **learning and awareness** — understanding how weak numeric passwords are cracked helps you choose stronger ones.
- Do **not** use these techniques against systems you do not own or have explicit permission to test.

---

## 📄 License

MIT — free to use, fork, and extend for educational purposes.
