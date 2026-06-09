# Python Log Analyzer

A beginner cybersecurity project written in Python.

Features:
- Reads log files
- Detects successful and failed logins
- Counts failed login attempts by IP address
- Detects possible brute-force attacks

Technologies:
- Python
- File Handling
- Dictionaries
- String Processing

Example Output:

Success: 1
Failed: 4

{
    '192.168.1.10': 3,
    '192.168.1.30': 1
}

WARNING: 192.168.1.10 failed 3 times
