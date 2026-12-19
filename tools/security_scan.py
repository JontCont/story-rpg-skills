#!/usr/bin/env python3
"""Public-repository safety scan.

Fails when tracked text appears to contain credentials or private data.
Findings print only file, line, and rule name; matched values are never echoed.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "node_modules", "dist", "__pycache__"}
BINARY_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip",
    ".gz", ".mp3", ".wav", ".ogg", ".mp4", ".woff", ".woff2",
}
FORBIDDEN_NAMES = {".env", "credentials.json", "service-account.json"}
FORBIDDEN_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}

# Build sensitive-looking fragments dynamically so this scanner does not flag
# its own rule definitions.
PRIVATE_KEY = "-----BEGIN " + r"(?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
LOCAL_PATH = r"(?:/" + "home" + r"/|/" + "Users" + r"/|[A-Za-z]:\\Users\\)"
DISCORD_CHANNEL = r"discord\.com/" + "channels" + r"/\d+"

RULES: list[tuple[str, re.Pattern[str]]] = [
    ("private-key", re.compile(PRIVATE_KEY)),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b")),
    ("github-fine-grained-token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("bearer-token", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{20,}")),
    (
        "secret-assignment",
        re.compile(
            r"(?i)\b(?:api[_-]?key|access[_-]?token|auth[_-]?token|password|passwd|secret|client[_-]?secret)\b"
            r"\s*[:=]\s*['\"](?!YOUR_|EXAMPLE|PLACEHOLDER|CHANGE_ME)[^'\"\s]{8,}['\"]"
        ),
    ),
    ("email-address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("discord-channel-link", re.compile(DISCORD_CHANNEL)),
    ("local-machine-path", re.compile(LOCAL_PATH)),
    ("long-numeric-id", re.compile(r"\b\d{15,}\b")),
    (
        "token-in-url",
        re.compile(r"(?i)https?://[^\s)]*[?&](?:token|api[_-]?key|secret|password)=[^\s&)]+"),
    ),
]


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        if path.is_file():
            files.append(path)
    return sorted(files)


def main() -> int:
    findings: list[str] = []
    scanned = 0

    for path in iter_files():
        rel = path.relative_to(ROOT).as_posix()
        name = path.name.lower()

        if name in FORBIDDEN_NAMES or (name.startswith(".env.") and name != ".env.example"):
            findings.append(f"{rel}: forbidden-env-file")
            continue
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            findings.append(f"{rel}: forbidden-credential-file")
            continue
        if path.suffix.lower() in BINARY_SUFFIXES or path.stat().st_size > 2_000_000:
            continue

        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        scanned += 1
        for line_no, line in enumerate(text.splitlines(), start=1):
            for rule, pattern in RULES:
                if pattern.search(line):
                    findings.append(f"{rel}:{line_no}: {rule}")

    if findings:
        print("Public-repository safety scan failed:")
        for finding in findings:
            print(f"- {finding}")
        print("Remove the private value, rotate it if it was real, and run the scan again.")
        return 1

    print(f"Public-repository safety scan passed ({scanned} text files scanned).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
