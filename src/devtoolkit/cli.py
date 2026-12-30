"""Command-line interface for Developer Toolkit."""

import argparse
import json
import sys

from devtoolkit.directory import analyze_directory, find_duplicate_files
from devtoolkit.environment import get_environment_info
from devtoolkit.files import sha256_file
from devtoolkit.json_tools import json_equal, pretty_json, validate_json
from devtoolkit.text import slugify
from devtoolkit.timestamps import unix_to_datetime


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="devtoolkit",
        description="A collection of practical developer utilities.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    slug_parser = commands.add_parser("slugify", help="Convert text into a URL-friendly slug")
    slug_parser.add_argument("text")

    format_parser = commands.add_parser("json-format", help="Pretty-print JSON")
    format_parser.add_argument("json_text")

    validate_parser = commands.add_parser("json-validate", help="Validate JSON text")
    validate_parser.add_argument("json_text")

    compare_parser = commands.add_parser("json-equal", help="Compare two JSON documents")
    compare_parser.add_argument("first")
    compare_parser.add_argument("second")

    hash_parser = commands.add_parser("sha256", help="Calculate a file's SHA-256 checksum")
    hash_parser.add_argument("path")

    commands.add_parser("env", help="Show Python runtime and platform information")

    report_parser = commands.add_parser("file-report", help="Summarize files in a directory")
    report_parser.add_argument("path")

    duplicates_parser = commands.add_parser("duplicates", help="Find duplicate files by content")
    duplicates_parser.add_argument("path")

    timestamp_parser = commands.add_parser("timestamp", help="Convert a Unix timestamp to UTC")
    timestamp_parser.add_argument("value", type=float)

    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        if args.command == "slugify":
            print(slugify(args.text))
        elif args.command == "json-format":
            print(pretty_json(args.json_text))
        elif args.command == "json-validate":
            valid = validate_json(args.json_text)
            print("Valid JSON" if valid else "Invalid JSON")
            return 0 if valid else 1
        elif args.command == "json-equal":
            equal = json_equal(args.first, args.second)
            print("JSON documents are equal" if equal else "JSON documents differ")
            return 0 if equal else 1
        elif args.command == "sha256":
            print(sha256_file(args.path))
        elif args.command == "env":
            print(json.dumps(get_environment_info(), indent=2))
        elif args.command == "file-report":
            print(json.dumps(analyze_directory(args.path), indent=2))
        elif args.command == "duplicates":
            groups = find_duplicate_files(args.path)
            if not groups:
                print("No duplicate files found.")
            for index, group in enumerate(groups, start=1):
                print(f"Duplicate group {index}:")
                for item in group:
                    print(f"  {item}")
        elif args.command == "timestamp":
            print(unix_to_datetime(args.value).isoformat())
        return 0
    except (OSError, ValueError, TypeError, OverflowError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
