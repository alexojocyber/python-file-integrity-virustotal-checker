import hashlib
import os
from pathlib import Path

import requests


API_KEY = os.getenv("VIRUSTOTAL_API_KEY")


def calculate_sha256(file_path):
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


def check_virustotal(file_path):
    if not API_KEY:
        raise RuntimeError(
            "VIRUSTOTAL_API_KEY is not set. "
            "Set it as an environment variable before running the script."
        )

    sha256_hash = calculate_sha256(file_path)
    url = f"https://www.virustotal.com/api/v3/files/{sha256_hash}"
    headers = {"x-apikey": API_KEY}

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("This file has no existing VirusTotal analysis result.")
        else:
            print(f"VirusTotal returned error {response.status_code}: {response.text}")

    except requests.exceptions.RequestException as error:
        print(f"Network error: {error}")

    else:
        stats = response.json()["data"]["attributes"]["last_analysis_stats"]

        print(f"\nFile: {Path(file_path).name}")
        print(f"SHA-256: {sha256_hash}")
        print("\nVirusTotal analysis results:")
        print(f"Malicious: {stats.get('malicious', 0)}")
        print(f"Suspicious: {stats.get('suspicious', 0)}")
        print(f"Harmless: {stats.get('harmless', 0)}")
        print(f"Undetected: {stats.get('undetected', 0)}")


if __name__ == "__main__":
    filename = input("Enter the path to the file: ").strip()

    try:
        check_virustotal(filename)
    except FileNotFoundError:
        print("File not found.")
    except PermissionError:
        print("Permission denied. Try a file you have permission to read.")
    except RuntimeError as error:
        print(error)