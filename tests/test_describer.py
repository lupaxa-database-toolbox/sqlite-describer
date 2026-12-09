"""DatabaseDescriber behaviour tests."""

from __future__ import annotations

import sqlite3

from lupaxa.sqlite_describer.core import DatabaseDescriber


def test_describe_reports_columns(tmp_path) -> None:
    database = tmp_path / "sample.db"
    connection = sqlite3.connect(database)
    connection.execute("CREATE TABLE widgets (id INTEGER PRIMARY KEY, label TEXT NOT NULL)")
    connection.commit()
    connection.close()

    text = DatabaseDescriber(str(database)).describe()

    assert "Table: widgets" in text
    assert "label" in text
    assert "TEXT" in text
