# File Integrity Monitor

A Python-based **File Integrity Monitoring (FIM)** tool that detects unauthorized modifications to log files using the **SHA-256** cryptographic hashing algorithm.

This project demonstrates the fundamental concepts of file integrity monitoring by generating and storing file hashes, comparing them with newly computed hashes, and reporting any discrepancies that may indicate file tampering.

---

# Introduction

Log files contain valuable information about system events, user activities, and security incidents. If an attacker modifies these files, important evidence may be hidden or altered.

This project helps detect unauthorized changes by calculating the SHA-256 hash of each monitored file. Since even a single character change produces a completely different hash value, any modification can be detected reliably.

The tool supports monitoring either a single log file or an entire directory of log files.

---

# Features

* Monitor a single file or an entire directory.
* Compute SHA-256 hashes for log files.
* Store file hashes for future verification.
* Detect modified files by comparing current hashes with stored hashes.
* Detect newly discovered files that have no stored hash.
* Update stored hashes after legitimate file modifications.
* Simple command-line interface (CLI).
* Lightweight implementation using only Python's standard library.

---

# How It Works

The tool operates in three different modes.

## 1. Initialize (`init`)

When the tool is executed for the first time, it scans the specified file or directory, calculates the SHA-256 hash for every file, and stores the results inside the local hash database.

Example:

```bash
python integrity_checker.py init /var/log
```

Output:

```text
Hashed: /var/log/syslog
Hashed: /var/log/auth.log

Hashes stored successfully.
```

---

## 2. Integrity Check (`check`)

During later executions, the tool recalculates the current hash values and compares them with the previously stored hashes.

If the hashes match:

```text
Unmodified
```

If the hashes differ:

```text
Modified
```

Example:

```bash
python integrity_checker.py check /var/log
```

Example output:

```text
Unmodified: /var/log/auth.log
Modified: /var/log/syslog
```

If a file has no previously stored hash:

```text
New file detected
```

---

## 3. Update (`update`)

Sometimes files are modified intentionally, such as when log files are rotated or updated by the operating system.

In these situations, the stored hash can be replaced with the new one.

Example:

```bash
python integrity_checker.py update /var/log/syslog
```

Output:

```text
Hash updated successfully.
```

---

# Project Structure

```text
file-integrity-monitor/
│
├── integrity_checker.py
├── .hashes
├── README.md
└── screenshots/
```

---

# Installation

Clone the repository.

```bash
git clone https://github.com/melike55/file-integrity-monitor.git
```

Move into the project directory.

```bash
cd file-integrity-monitor
```

No third-party packages are required.

This project only uses Python's standard libraries.

---

# Usage

Initialize the hash database.

```bash
python integrity_checker.py init /path/to/logs
```

Check file integrity.

```bash
python integrity_checker.py check /path/to/logs
```

Update the stored hash of a modified file.

```bash
python integrity_checker.py update /path/to/log/file
```

---

# Example Output

Initialization

```text
Hashed: /var/log/syslog
Hashed: /var/log/auth.log

Hashes stored successfully.
```

Integrity verification

```text
Unmodified: /var/log/auth.log
Modified: /var/log/syslog
```

Hash update

```text
Hash updated successfully.
```

---

# Screenshots


### 1. Initialize Hash Database

The `init` command scans all files in the target directory, computes their SHA-256 hashes, and stores them in the local hash database (`.hashes`) for future integrity verification.

![Initialize](screenshots/init.png)

---

### 2. Verify File Integrity

After initialization, the `check` command recalculates the hashes of all monitored files and compares them with the stored values. Since no file has been modified yet, all files are reported as **Unmodified**.

![Integrity Check](screenshots/check.png)

---

### 3. Simulating File Tampering

To simulate file tampering, additional content was appended to `syslog.txt`. Even a small modification changes the SHA-256 hash value completely.

![Modify Log](screenshots/modify-log.png)

---

### 4. Detecting File Modification

After modifying `syslog.txt`, the integrity check detects that the current hash no longer matches the stored value. The modified file is reported while the remaining files remain unchanged.

![Modified](screenshots/modified.png)

---

### 5. Updating the Stored Hash

When a file is modified intentionally, the stored hash can be updated using the `update` command. After updating the hash database, the modified file is recognized as **Unmodified** during subsequent integrity checks.

![Update](screenshots/update.png)

---


# Technologies Used

* Python 3
* SHA-256 (hashlib)
* JSON
* File System Operations (os)
* Command Line Interface (CLI)

---

# What I Learned

Through this project, I gained practical experience with:

* Cryptographic hashing using SHA-256
* File Integrity Monitoring (FIM)
* Detecting unauthorized file modifications
* Working with files and directories in Python
* JSON data storage
* Command-line application development
* Basic cybersecurity concepts related to log integrity

---

# Future Improvements

Possible future enhancements include:

* Real-time monitoring using Watchdog
* Email alert notifications
* Slack or Discord integration
* AI-based anomaly detection
* SQLite database support
* Web dashboard
* Docker support
* Scheduled integrity scans
* Multi-threaded hash calculation

---

# Acknowledgements

This project was developed as a solution to the **File Integrity Checker** project from roadmap.sh's Cyber Security Projects roadmap.

The project idea and requirements were provided by roadmap.sh, while the implementation  were developed by me.

Original project:
https://roadmap.sh/projects/file-integrity-checker


