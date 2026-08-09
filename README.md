# Python File Integrity & VirusTotal Checker

A Python-based cybersecurity utility for verifying file integrity with SHA-256 checksums and checking a file hash against VirusTotal analysis results.

## Project Overview

This project was developed during my Python cybersecurity practical training as part of my SIWES placement.

It demonstrates two related security tasks:

1. Verifying file integrity by calculating a SHA-256 hash and comparing it with an expected hash.
2. Calculating a file's SHA-256 hash and querying VirusTotal for existing analysis results associated with that hash.

## Features

- Calculates SHA-256 hashes for files
- Compares a calculated hash with an expected hash
- Reports whether file integrity verification passes or fails
- Supports interactive input and command-line arguments for checksum verification
- Handles common file and permission errors
- Queries VirusTotal by SHA-256 file hash
- Displays VirusTotal `last_analysis_stats`, including malicious, suspicious, harmless, and undetected results
- Uses an environment variable for the VirusTotal API key

## Technologies Used

- Python
- `hashlib`
- `argparse`
- `os`
- `requests`
- SHA-256
- VirusTotal API

## Installation

Clone the repository and install the required dependency:

```bash
git clone https://github.com/YOUR-USERNAME/python-file-integrity-virustotal-checker.git
cd python-file-integrity-virustotal-checker
pip install -r requirements.txt
```

## Usage

### File Integrity Verification

Run the checksum verifier interactively:

```bash
python checksum_verifier.py
```

Or provide the file path and expected SHA-256 hash as arguments:

```bash
python checksum_verifier.py path/to/file.exe EXPECTED_SHA256_HASH
```

The script calculates the file's SHA-256 hash and compares it with the expected value.

## Example Output

The tool calculates a file's SHA-256 hash and retrieves existing VirusTotal analysis statistics.

![VirusTotal hash lookup result](<img width="1550" height="295" alt="virustotal-resul" src="https://github.com/user-attachments/assets/abdda84f-1790-4ba6-b1e5-88f3106c4eda" />
)

## Security Note

Do not store API keys directly in source code or commit them to GitHub.

### VirusTotal Hash Lookup

Set your VirusTotal API key as an environment variable.

Windows PowerShell:

```powershell
$env:VIRUSTOTAL_API_KEY="your_api_key_here"
```

macOS/Linux:

```bash
export VIRUSTOTAL_API_KEY="your_api_key_here"
```

Then run:

```bash
python virustotal_checker.py
```

The VirusTotal component performs a hash lookup. It does not need to upload the file itself.

## Security Note

Do not store API keys directly in source code or commit them to GitHub. This project reads the VirusTotal API key from the `VIRUSTOTAL_API_KEY` environment variable.

## Disclaimer

This project was created for educational and defensive cybersecurity training. Only analyse files you are authorized to inspect and follow VirusTotal's terms of service.
