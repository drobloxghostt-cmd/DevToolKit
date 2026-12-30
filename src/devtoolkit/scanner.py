"""Local, read-only checks for accidentally exposed credentials.

The scanner reports locations and rule names only. It never prints matched
credential values and never sends file contents over the network.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import re

@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    rule: str
    message: str

_PATTERNS: tuple[tuple[str, re.Pattern[str], str], ...] = (
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key material detected."),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "Possible AWS access key ID detected."),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b"), "Possible GitHub token detected."),
    ("generic-secret-assignment", re.compile(
        r"""(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\b\s*[:=]\s*["']?(?!\$\{|<|\*{3}|your[_ -]|changeme\b|example\b|dummy\b)[A-Za-z0-9_./+=-]{8,}"""
    ), "Possible hard-coded secret assignment detected."),
)

DEFAULT_IGNORES = {
    ".git", ".venv", "venv", "__pycache__", "node_modules",
    "dist", "build", ".mypy_cache", ".pytest_cache",
}
TEXT_SUFFIXES = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".json", ".yaml", ".yml",
    ".toml", ".ini", ".cfg", ".env", ".sh", ".md", ".txt", ".properties",
}

def scan_text(text: str, path: str = "<memory>") -> list[Finding]:
    """Scan text and return findings without exposing matched values."""
    findings: list[Finding] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for rule, pattern, message in _PATTERNS:
            if pattern.search(line):
                findings.append(Finding(path, line_number, rule, message))
    return findings

def scan_path(root: str | Path) -> list[Finding]:
    """Recursively scan supported text files under root; never follow symlinks."""
    target = Path(root)
    if not target.exists():
        raise FileNotFoundError(f"Path does not exist: {target}")
    if target.is_file():
        candidates = [target]
        base = target.parent
    else:
        base = target
        candidates = []
        for item in target.rglob("*"):
            if item.is_symlink() or not item.is_file():
                continue
            if any(part in DEFAULT_IGNORES for part in item.parts):
                continue
            if item.name.startswith(".") and item.name != ".env" and not item.name.startswith(".env."):
                continue
            if item.suffix.lower() in TEXT_SUFFIXES or item.name in {".env", "Dockerfile"}:
                candidates.append(item)

    findings: list[Finding] = []
    for item in candidates:
        if item.is_symlink() or (item.suffix.lower() not in TEXT_SUFFIXES and item.name not in {".env", "Dockerfile"}):
            continue
        try:
            content = item.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        try:
            display_path = str(item.relative_to(base))
        except ValueError:
            display_path = item.name
        findings.extend(scan_text(content, display_path))
    return findings

def findings_as_dicts(findings: list[Finding]) -> list[dict[str, object]]:
    """Convert findings to JSON-serializable dictionaries."""
    return [asdict(finding) for finding in findings]
