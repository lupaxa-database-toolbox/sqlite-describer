<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">SQLite Describer</h1>

SQLite Describer prints the column layout of tables in a SQLite database file. Each table is a text table of field, type, nullability, key, and default, read from `PRAGMA table_info`.

The PyPI name is `lupaxa-sqlite-describer`. The import path is `lupaxa.sqlite_describer`. The console script is `sqlite-describer`.

## Install

```bash
pip install lupaxa-sqlite-describer
```

Requires Python 3.11 or newer. There is no database driver to install. SQLite comes with Python.

## Examples

Describe every user table in a file:

```bash
sqlite-describer --database ./shop.sqlite
```

Describe two tables and write the report to a file:

```bash
sqlite-describer \
  --database ./shop.sqlite \
  --tables customers,orders \
  --output schema.txt
```

A report for one table looks like this:

```text
Table: customers

Field  Type     Null  Key  Default
id     INTEGER  NO    PRI
email  TEXT     NO
name   TEXT     YES
```

Omit `--tables` to include every table recorded in `sqlite_master`. Omit `--output` to print to the terminal.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
