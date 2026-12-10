"""SQLite database connection, transactions and migrations."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path


MIGRATIONS = Path(__file__).parent / "migrations"


class Database:
    def __init__(self, path: str):
        self.path = path
        Path(path).parent.mkdir(parents=True, exist_ok=True)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 5000")
        return conn

    @contextmanager
    def session(
        self, write: bool = False
    ) -> Iterator[sqlite3.Connection]:
        """Commit if successful, rollback if an error occurs."""
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield conn
            conn.execute("COMMIT")
        except BaseException:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
        finally:
            conn.close()

    def migrate(self) -> list[str]:
        """Apply pending migrations and return their filenames."""
        applied: list[str] = []

        with self.session(write=True) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    name TEXT PRIMARY KEY,
                    applied_at REAL NOT NULL
                )
                """
            )

            migrations = sorted(MIGRATIONS.glob("*.sql"))

            for migration in migrations:
                name = migration.name

                exists = conn.execute(
                    "SELECT 1 FROM schema_migrations WHERE name = ?",
                    (name,),
                ).fetchone()

                if exists:
                    continue

                sql = migration.read_text(encoding="utf-8")
                statements = []
                statement = ""

                for line in sql.splitlines(keepends=True):
                    statement += line
                    if sqlite3.complete_statement(statement):
                        if statement.strip():
                            statements.append(statement)
                        statement = ""

                if statement.strip():
                    raise ValueError(f"Incomplete SQL in {name}")

                for sql_statement in statements:
                    conn.execute(sql_statement)

                conn.execute(
                    "INSERT INTO schema_migrations (name, applied_at) "
                    "VALUES (?, ?)",
                    (name, __import__("time").time()),
                )

                applied.append(name)

        return applied