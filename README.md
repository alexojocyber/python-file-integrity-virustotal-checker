# Python File Integrity & VirusTotal Checker

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)
![VirusTotal](https://img.shields.io/badge/API-VirusTotal-0D7377?style=flat)
![SHA-256](https://img.shields.io/badge/Hash-SHA--256-success?style=flat)
![NIST](https://img.shields.io/badge/Framework-NIST%20SI--7-blue?style=flat)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat)

---

## Overview

File integrity verification is a foundational security control — it answers a critical question: **has this file been tampered with?**

Attackers frequently modify system binaries, malware drops files that mimic legitimate software, and supply chain attacks replace trusted executables with malicious versions. Without a reliable way to verify file integrity, organisations cannot detect these changes.

This project provides two Python-based security tools built during SIWES defensive security training at HiiT PLC:

1. **`checksum_verifier.py`** — calculates a file's SHA-256 hash and compares it against a known-good expected hash, reporting whether the file is intact or has been modified
2. **`virustotal_checker.py`** — calculates a file's SHA-256 hash and queries the VirusTotal API for existing malware analysis results associated with that hash

Both tools demonstrate real-world security automation techniques used in SOC environments, malware analysis workflows, and incident response.

---

## Features

**File Integrity Checker (`checksum_verifier.py`)**
- Calculates SHA-256 hash for any file
- Compares calculated hash against an expected known-good value
- Reports PASS or FAIL with clear output
- Supports both interactive mode and command-line arguments
- Handles file not found, permission errors, and invalid input gracefully

**VirusTotal Hash Lookup (`virustotal_checker.py`)**
- Calculates SHA-256 hash of a target file
- Queries VirusTotal API for existing analysis results
- Displays full `last_analysis_stats` — malicious, suspicious, harmless, and undetected vendor counts
- Reads API key securely from environment variable — never hardcoded
- Does not upload the file — hash-only lookup protects sensitive file contents

---

## Technologies Used

| Technology | Purpose |
|-----------|---------|
| Python 3 | Core scripting language |
| `hashlib` | SHA-256 hash computation |
| `argparse` | Command-line argument parsing |
| `requests` | VirusTotal API HTTP calls |
| `os` | Environment variable access for API key |
| SHA-256 | Cryptographic hash algorithm |
| VirusTotal API v3 | Malware intelligence lookup |

---

## Installation

```bash
# Clone the repository
git clone https://github.com/alexojocyber/python-file-integrity-virustotal-checker.git
cd python-file-integrity-virustotal-checker

# Install required dependency
pip install -r requirements.txt
```

**Requirements:**
```
requests
```

---

## Usage

### Tool 1 — File Integrity Verification

**Interactive mode:**
```bash
python checksum_verifier.py
```

**Command-line mode:**
```bash
python checksum_verifier.py path/to/file.exe EXPECTED_SHA256_HASH
```

**Example:**
```bash
python checksum_verifier.py malware_sample.exe a3f5c2e1b4d6f8a9...

[*] Calculating SHA-256 hash for: malware_sample.exe
[*] Calculated Hash: a3f5c2e1b4d6f8a9...
[*] Expected Hash:   a3f5c2e1b4d6f8a9...
[✓] INTEGRITY CHECK PASSED — File has not been modified.
```

**If the file has been tampered with:**
```bash
[✗] INTEGRITY CHECK FAILED — File hash does not match expected value.
    This file may have been modified or corrupted.
```

---

### Tool 2 — VirusTotal Hash Lookup

**Step 1 — Set your VirusTotal API key as an environment variable:**

```bash
# macOS/Linux
export VIRUSTOTAL_API_KEY="your_api_key_here"

# Windows PowerShell
$env:VIRUSTOTAL_API_KEY="your_api_key_here"
```

> Get a free API key at [virustotal.com](https://www.virustotal.com) — free tier allows 4 lookups per minute.

**Step 2 — Run the checker:**
```bash
python virustotal_checker.py
```

**Example Output:**
```
[*] Calculating SHA-256 hash...
[*] Hash: 44d88612fea8a8f36de82e1278abb02f...
[*] Querying VirusTotal...

[+] VirusTotal Analysis Results:
    Malicious:   58
    Suspicious:  2
    Harmless:    0
    Undetected:  12
```

![VirusTotal Result](virustotal-result.png)

---

## How It Works

### SHA-256 File Integrity Check

```
File on Disk  →  hashlib.sha256()  →  Calculated Hash
                                             ↓
                                    Compare with Expected Hash
                                             ↓
                               PASS (hashes match) or FAIL (modified)
```

SHA-256 produces a unique 256-bit fingerprint for any file. Even a single changed byte produces a completely different hash — making it impossible to tamper with a file without detection.

### VirusTotal Hash Lookup

```
File on Disk  →  hashlib.sha256()  →  SHA-256 Hash
                                             ↓
                              VirusTotal API v3 (hash lookup)
                                             ↓
                          last_analysis_stats (70+ AV engine results)
```

The tool never uploads the file — it only sends the hash. VirusTotal checks this hash against its database of previously analysed files and returns results from 70+ antivirus engines.

---

## Security Considerations

**API Key Protection:**
- API key is read from the `VIRUSTOTAL_API_KEY` environment variable — never hardcoded in source code
- Never commit API keys to GitHub — use environment variables or a `.env` file (add to `.gitignore`)

**Hash Algorithm Choice:**
- SHA-256 is cryptographically secure and collision-resistant — suitable for file integrity verification
- MD5 and SHA-1 are deprecated for security use cases due to known collision vulnerabilities

**VirusTotal Privacy:**
- This tool performs hash lookups only — the file is never uploaded to VirusTotal
- This is important when working with sensitive or confidential files

---

## Security Framework Mapping

| Control | Framework | Description |
|---------|-----------|-------------|
| **SI-7** | NIST SP 800-53 | Software, Firmware & Information Integrity — verify integrity of files and executables |
| **SI-3** | NIST SP 800-53 | Malicious Code Protection — detect malware using hash-based analysis |
| **A.12.2** | ISO 27001 | Protection from malware — controls against malicious code |
| **T1027** | MITRE ATT&CK | Obfuscated Files — attackers modify files to evade detection; this tool catches that |
| **T1553** | MITRE ATT&CK | Subvert Trust Controls — attackers replace trusted files; integrity checking detects this |

---

## Real-World Use Cases

This type of tooling is used in real SOC and incident response workflows:

- **Malware analysis** — verify whether a suspicious file matches known malware hashes in VirusTotal
- **Supply chain security** — verify downloaded software matches the vendor-published SHA-256 hash before installation
- **Incident response** — check whether system binaries have been modified by an attacker during a compromise
- **File transfer verification** — confirm files arrived intact during secure transfer
- **Threat hunting** — bulk hash checking of files in a directory against VirusTotal database

---

## Project Structure

```
python-file-integrity-virustotal-checker/
│
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── .gitignore                   # Excludes API keys and sensitive files
│
├── checksum_verifier.py         # SHA-256 file integrity checker
├── virustotal_checker.py        # VirusTotal hash lookup tool
│
└── virustotal-result.png        # Example VirusTotal output screenshot
```

---

## Skills Demonstrated

| Skill | Details |
|-------|---------|
| Python Security Scripting | Built two functional security tools using Python standard library and API integration |
| SHA-256 Hashing | Applied `hashlib` for cryptographic file integrity verification |
| REST API Integration | Integrated VirusTotal API v3 with proper authentication via environment variables |
| Secure Coding | API key management via environment variables — no hardcoded secrets |
| Error Handling | Graceful handling of file errors, permission issues, and API failures |
| Security Automation | Automated manual security tasks — file verification and malware lookup |
| NIST Framework Mapping | Mapped tool functionality to NIST SP 800-53 SI-7, SI-3 controls |
| MITRE ATT&CK Awareness | T1027 and T1553 — attack techniques this tool helps detect |

---

## Disclaimer

This project was created for educational and defensive cybersecurity training purposes. Only analyse files you are authorised to inspect and comply with VirusTotal's terms of service.

---

## Author

**Alex Ojo** — Cybersecurity Student | Python Security Automation  
🔗 [GitHub](https://github.com/alexojocyber) | [LinkedIn](https://www.linkedin.com/in/alex-ojo-ab9252185) | [Portfolio](https://alexojocyber.github.io)
