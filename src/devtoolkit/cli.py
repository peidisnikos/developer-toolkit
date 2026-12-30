"""Command-line interface for Developer Toolkit."""

import argparse
import sys

from devtoolkit.files import sha256_file
from devtoolkit.json_tools import pretty_json, validate_json
from devtoolkit.text import slugify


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

    hash_parser = commands.add_parser("sha256", help="Calculate a file's SHA-256 checksum")
    hash_parser.add_argument("path")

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
        elif args.command == "sha256":
            print(sha256_file(args.path))
        return 0
    except (OSError, ValueError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
