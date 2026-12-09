"""Command-line interface for sqlite-describer."""

from __future__ import annotations

import argparse
import sqlite3
import sys

from lupaxa.sqlite_describer.core import DatabaseDescriber


def parse_arguments(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Describe SQLite database tables.")
    parser.add_argument("--database", required=True, help="Path to the SQLite database file")
    parser.add_argument("--output", help="Output filename (optional; prints to the screen when omitted)")
    parser.add_argument("--tables", help="Comma-separated list of table names (optional; all user tables when omitted)")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_arguments(argv)
    tables = [name.strip() for name in args.tables.split(",") if name.strip()] if args.tables else None
    describer = DatabaseDescriber(database=args.database, tables=tables)
    try:
        text = describer.describe()
    except sqlite3.Error as err:
        print(f"Error: {err}", file=sys.stderr)
        raise SystemExit(1) from err
    if args.output:
        with open(args.output, "w", encoding="utf-8") as outfile:
            outfile.write(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
