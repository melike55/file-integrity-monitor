#!/usr/bin/env python3

# This script supports the following commands:
# init   : Calculate and store the initial hashes of files.
# check  : Recalculate hashes and compare them with the stored hashes
#          to determine whether files have been modified.
# update : Update the stored hash after legitimate file modifications.

import os
import sys
import hashlib
import json

HASH_DB = ".hashes"


def compute_hash(file_path):
    """Compute SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def load_hashes():
    """Load stored hashes from HASH_DB file."""
    if not os.path.exists(HASH_DB):
        return {}
    with open(HASH_DB, "r") as f:
        return json.load(f)


def save_hashes(hashes):
    """Save hashes to HASH_DB file."""
    with open(HASH_DB, "w") as f:
        json.dump(hashes, f, indent=2)


def init(path):
    """Initialize hashes for all files in a directory or a single file."""
    hashes = {}
    if os.path.isdir(path):
        for root, _, files in os.walk(path):
            for file in files:
                full_path = os.path.join(root, file)
                try:
                    hashes[full_path] = compute_hash(full_path)
                    print(f"Hashed: {full_path}")
                except Exception as e:
                    print(f"Error hashing {full_path}: {e}")
    elif os.path.isfile(path):
        hashes[path] = compute_hash(path)
        print(f"Hashed: {path}")
    else:
        print(f"Path not found: {path}")
        sys.exit(1)

    save_hashes(hashes)
    print("✅ Hashes stored successfully.")


def check(path):
    """Check current hashes against stored hashes."""
    stored_hashes = load_hashes()

    if not stored_hashes:
        print("No stored hashes found. Please run init first.")
        sys.exit(1)

    paths_to_check = []

    if os.path.isdir(path):
        for root, _, files in os.walk(path):
            for file in files:
                paths_to_check.append(os.path.join(root, file))

    elif os.path.isfile(path):
        paths_to_check.append(path)

    else:
        print(f"Path not found: {path}")
        sys.exit(1)

    for file_path in paths_to_check:
        try:
            current_hash = compute_hash(file_path)
            stored_hash = stored_hashes.get(file_path)

            if stored_hash is None:
                print(f"⚠️ New file detected (no stored hash): {file_path}")

            elif current_hash == stored_hash:
                print(f"✅ Unmodified: {file_path}")

            else:
                print(f"❌ Modified: {file_path}")

        except Exception as e:
            print(f"⚠️ Skipping {file_path}: {e}")


def update(path):
    """Update the stored hash for a file."""
    if not os.path.isfile(path):
        print(f"File not found: {path}")
        sys.exit(1)

    stored_hashes = load_hashes()

    if not stored_hashes:
        print("No stored hashes found. Please run init first.")
        sys.exit(1)

    try:
        new_hash = compute_hash(path)
        stored_hashes[path] = new_hash
        save_hashes(stored_hashes)
        print(f"🔄 Hash updated successfully for {path}.")

    except Exception as e:
        print(f"Error updating hash for {path}: {e}")


def print_usage():
    print(f"Usage: {sys.argv[0]} <init|check|update> <path>")


def main():
    if len(sys.argv) != 3:
        print_usage()
        sys.exit(1)

    command = sys.argv[1]
    path = sys.argv[2]

    if command == "init":
        init(path)

    elif command == "check":
        check(path)

    elif command == "update":
        update(path)

    else:
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()


# -----------------------------
# Usage Examples
# -----------------------------

# Initialize hashes for all files in a directory
# python integrity_checker.py init /var/log

# Check for file modifications
# python integrity_checker.py check /var/log

# Update the stored hash for a modified file
# python integrity_checker.py update /var/log/syslog