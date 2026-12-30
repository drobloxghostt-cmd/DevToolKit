"""Command-line interface for DevToolKit."""
from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .scanner import findings_as_dicts, scan_path

def main() -> int:
    parser = argparse.ArgumentParser(
        prog="devtoolkit",
        description="Small local checks for safer developer workflows.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("path", nargs="?", default=".", help="File or directory to scan (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()

    try:
        findings = scan_path(args.path)
    except (FileNotFoundError, NotADirectoryError, PermissionError) as exc:
        print(f"devtoolkit: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(findings_as_dicts(findings), indent=2))
    elif findings:
        print(f"Found {len(findings)} possible credential exposure(s):")
        for finding in findings:
            print(f"  {finding.path}:{finding.line}  [{finding.rule}] {finding.message}")
        print("\nReview each match manually. No matched secret values are displayed.")
    else:
        print("No supported credential patterns found.")
    return 1 if findings else 0

if __name__ == "__main__":
    raise SystemExit(main())
