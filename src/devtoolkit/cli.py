"""Command-line interface for DevToolKit."""
from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .scanner import Finding, findings_as_dicts, scan_path


def findings_as_sarif(findings: list[Finding]) -> dict[str, object]:
    """Convert findings to SARIF 2.1.0 without including matched values."""
    rule_descriptions = {
        "private-key": "Private key material detected.",
        "aws-access-key": "Possible AWS access key ID detected.",
        "github-token": "Possible GitHub token detected.",
        "generic-secret-assignment": "Possible hard-coded secret assignment detected.",
    }
    rules = [
        {
            "id": rule_id,
            "shortDescription": {"text": description},
        }
        for rule_id, description in rule_descriptions.items()
    ]
    results = [
        {
            "ruleId": finding.rule,
            "level": "warning",
            "message": {"text": finding.message},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": finding.path.replace("\\", "/")},
                        "region": {"startLine": finding.line},
                    }
                }
            ],
        }
        for finding in findings
    ]
    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "DevToolKit",
                        "version": __version__,
                        "informationUri": "https://github.com/drobloxghostt-cmd/DevToolKit",
                        "rules": rules,
                    }
                },
                "results": results,
            }
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="devtoolkit",
        description="Small local checks for safer developer workflows.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "path", nargs="?", default=".",
        help="File or directory to scan (default: current directory)",
    )
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    output.add_argument(
        "--sarif", action="store_true",
        help="Print SARIF 2.1.0 for compatible code-scanning tools",
    )
    args = parser.parse_args()

    try:
        findings = scan_path(args.path)
    except (FileNotFoundError, NotADirectoryError, PermissionError) as exc:
        print(f"devtoolkit: {exc}", file=sys.stderr)
        return 2

    if args.sarif:
        print(json.dumps(findings_as_sarif(findings), indent=2))
    elif args.json:
        print(json.dumps(findings_as_dicts(findings), indent=2))
    elif findings:
        print(f"Found {len(findings)} possible credential exposure(s):")
        for finding in findings:
            print(f"  {finding.path}:{finding.line}  [{finding.rule}] {finding.message}")
        print("\\nReview each match manually. No matched secret values are displayed.")
    else:
        print("No supported credential patterns found.")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
