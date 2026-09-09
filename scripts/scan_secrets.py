from __future__ import annotations

import re
from pathlib import Path

PATTERNS = {
    "private_key": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "credential_assignment": re.compile(
        r"(?i)(?:api[_-]?key|secret|password)\s*[:=]\s*[\"'][^\"']{8,}"
    ),
    "private_url": re.compile(r"https?://(?:localhost|[^/ ]+\.(?:internal|local))(?:/|\b)"),
}
SKIP = {".git", ".venv", "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache"}


def main() -> int:
    findings: list[str] = []
    for path in Path(".").rglob("*"):
        skipped = any(part in SKIP for part in path.parts)
        if not path.is_file() or skipped or path.name == "scan_secrets.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for name, pattern in PATTERNS.items():
            if pattern.search(text):
                findings.append(f"{path}: {name}")
    if findings:
        print("SECRET SCAN FAILED")
        print(*findings, sep="\n")
        return 1
    print("Secret scan passed: no configured patterns found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
