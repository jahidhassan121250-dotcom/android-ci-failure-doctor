"""CLI entry point for Android CI Failure Doctor.

This tool is local-only: it reads a log file or stdin, detects known
Android CI failure patterns, and outputs text or JSON. It never executes
log content, never uploads logs, never uses the network, and never applies fixes.
"""

import argparse
import json
import sys

from ci_doctor.rules import analyze


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="ci-doctor",
        description="Diagnose Android CI build failures from log files (local-only).",
    )
    parser.add_argument(
        "logfile",
        nargs="?",
        default="-",
        help="Path to log file, or '-' to read from stdin (default: -)",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    args = parser.parse_args(argv)

    # Read log content
    if args.logfile == "-":
        log_text = sys.stdin.read()
    else:
        try:
            with open(args.logfile, "r", encoding="utf-8", errors="replace") as f:
                log_text = f.read()
        except (OSError, IOError) as exc:
            print(f"Error reading log file: {exc}", file=sys.stderr)
            sys.exit(2)

    findings = analyze(log_text)

    if args.format == "json":
        output = {
            "findings": findings,
            "summary": {
                "total_findings": len(findings),
                "categories": sorted(set(f["category"] for f in findings)),
            },
        }
        print(json.dumps(output, indent=2))
    else:
        if not findings:
            print("No known Android CI failure patterns detected.")
        else:
            print(f"Detected {len(findings)} issue(s):\n")
            for finding in findings:
                print(f"  [{finding['category']}] {finding['description']}")


if __name__ == "__main__":
    main()
