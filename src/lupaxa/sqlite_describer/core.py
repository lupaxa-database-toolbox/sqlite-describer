"""Describe SQLite table structures."""

from __future__ import annotations

import sqlite3
from collections.abc import Sequence


def _quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def format_table(headers: Sequence[str], rows: Sequence[Sequence[object]]) -> str:
    """Render a simple fixed-width text table."""
    str_rows = [[str(cell) for cell in row] for row in rows]
    widths = [len(header) for header in headers]
    for row in str_rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))
    lines = [
        "  ".join(header.ljust(widths[index]) for index, header in enumerate(headers)),
        "  ".join("-" * width for width in widths),
    ]
    for row in str_rows:
        lines.append("  ".join(cell.ljust(widths[index]) for index, cell in enumerate(row)))
    return "\n".join(lines)


class DatabaseDescriber:
    """List columns for SQLite tables using ``PRAGMA table_info``."""

    def __init__(self, database: str, *, tables: Sequence[str] | None = None) -> None:
        self.database = database
        self.tables = list(tables) if tables is not None else None

    def _connect(self) -> tuple[sqlite3.Connection, sqlite3.Cursor]:
        connection = sqlite3.connect(self.database)
        return connection, connection.cursor()

    def _list_tables(self, cursor: sqlite3.Cursor) -> list[str]:
        if self.tables is not None:
            return list(self.tables)
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        return [row[0] for row in cursor.fetchall()]

    def _describe_table(self, cursor: sqlite3.Cursor, table: str) -> str:
        cursor.execute(f"PRAGMA table_info({_quote_identifier(table)})")
        description = cursor.fetchall()
        rows = [
            [
                row[1],
                row[2],
                "YES" if row[3] == 0 else "NO",
                "PRI" if row[5] else "",
                "" if row[4] is None else row[4],
            ]
            for row in description
        ]
        return format_table(["Field", "Type", "Null", "Key", "Default"], rows)

    def describe(self) -> str:
        """Return a text description of the selected tables."""
        connection, cursor = self._connect()
        try:
            parts: list[str] = []
            for table in self._list_tables(cursor):
                parts.append(f"\nTable: {table}\n")
                parts.append(self._describe_table(cursor, table))
                parts.append("")
            return "\n".join(parts).rstrip() + ("\n" if parts else "")
        finally:
            cursor.close()
            connection.close()
