"""Connects to the SQLite database. You don't need to change this file.

In a route:
    from db import get_db
    row = get_db().execute("SELECT ... FROM member WHERE m_Username = ?", (username,)).fetchone()

The ? is a placeholder: sqlite3 sends the value separately from the SQL (a prepared
statement), so what the user typed can never change the query.
fetchone() returns one row (use it like a dictionary: row["m_DisplayName"]) or None.
"""
import sqlite3
from pathlib import Path

import click
from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    Path(current_app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.executescript(Path(current_app.root_path, "schema.sql").read_text(encoding="utf-8"))
    conn.commit()
    conn.close()


@click.command("init-db")
def init_db_command():
    """flask --app app init-db : delete the database and rebuild it from schema.sql."""
    init_db()
    click.echo("Database created from schema.sql.")


@click.command("sql")
@click.argument("statement")
def sql_command(statement):
    """flask --app app sql "SELECT * FROM member" : run one SQL statement and print the result."""
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    cur = conn.execute(statement)
    conn.commit()
    if cur.description:
        for row in cur.fetchall():
            click.echo(dict(row))
    else:
        click.echo(f"{cur.rowcount} row(s) changed.")
    conn.close()


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
    app.cli.add_command(sql_command)
    if not Path(app.config["DATABASE"]).exists():
        with app.app_context():
            init_db()
