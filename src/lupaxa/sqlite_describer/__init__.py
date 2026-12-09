"""Describe SQLite table structures."""

from lupaxa.sqlite_describer.core import DatabaseDescriber, format_table
from lupaxa.sqlite_describer.version import __version__, get_version

__all__ = ["DatabaseDescriber", "__version__", "format_table", "get_version"]
