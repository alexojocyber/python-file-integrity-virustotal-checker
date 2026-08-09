# File Integrity Verification Tool Computes and verifies 
# SHA-256 checksums for downloaded files 
# (e.g. Kali Linux ISO / VMware images) 
# to confirm they have not been corrupted or tampered with. 
# Usage (interactive): python checksum_verifier.py 
# Usage (command-line arguments): python checksum_verifier.py -f
#  <file_path> -e <expected_hash>


import hashlib
import argparse
import sys


def compute_sha256(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as f:
            # Read and hash the file in fixed-size chunks
            for chunk in iter(lambda: f.read(4096), b""):
                sha256.update(chunk)
        return sha256.hexdigest()

    except FileNotFoundError:
        # File path does not exist
        print(f"[!] Error: The file '{file_path}' does not exist. "
              f"Please check the path and try again.")
        return None

    except PermissionError:
        # File exists but cannot be accessed
        print(f"[!] Error: Permission denied when trying to read "
              f"'{file_path}'.")
        return None

    except OSError as e:
        # Handle unexpected read errors
        print(f"[!] Error: An unexpected problem occurred while "
              f"reading the file: {e}")
        return None


def display_result(calculated_hash, expected_hash=None):
    print("\n[+] Computing SHA-256 hash, please wait...\n")
    print(f"Calculated Hash : {calculated_hash}")

    if expected_hash:
        print(f"Expected Hash   : {expected_hash}")

        # Compare hashes (case-insensitive)
        if calculated_hash.lower() == expected_hash.lower():
            print("\n[PASS] INTEGRITY VERIFIED — "
                  "The file is authentic and unmodified.\n")
        else:
            print("\n[FAIL] INTEGRITY CHECK FAILED — "
                  "The file may be corrupted or tampered with.\n")
    else:
        print("\n[i] No expected hash was provided, so only the "
              "computed hash is shown above.\n")


def get_interactive_input():
    file_path = input("Enter the path to the file: ").strip()

    if not file_path:
        print("[!] Error: No file path was entered. Exiting.")
        sys.exit(1)

    expected_hash = input(
        "Enter the official SHA-256 hash (press Enter to skip): "
    ).strip()

    if not expected_hash:
        expected_hash = None

    return file_path, expected_hash


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Verify a file's integrity using its SHA-256 checksum."
    )

    parser.add_argument(
        "-f", "--file",
        help="Path to the file you want to verify"
    )

    parser.add_argument(
        "-e", "--expected",
        help="The official/expected SHA-256 hash to compare against",
        default=None
    )

    return parser.parse_args()


def main():
    args = parse_arguments()

    # Use command-line arguments if provided; otherwise, use interactive input
    if args.file:
        file_path = args.file
        expected_hash = args.expected
    else:
        file_path, expected_hash = get_interactive_input()

    calculated_hash = compute_sha256(file_path)

    # Display results only if hashing succeeded
    if calculated_hash:
        display_result(calculated_hash, expected_hash)


if __name__ == "__main__":
    main()