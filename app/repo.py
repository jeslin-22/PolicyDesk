"""Tenant-safe database repository functions."""

import hashlib
import json
import sqlite3

from app.domain import Chunk, User


def _user_from_row(row: sqlite3.Row) -> User:
    departments = frozenset(
        item for item in row["departments"].split(",") if item
    )
    return User(
        id=row["id"],
        tenant_id=row["tenant_id"],
        email=row["email"],
        role=row["role"],
        departments=departments,
    )


def add_tenant(conn: sqlite3.Connection, tenant_id: str, name: str) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO tenants (id, name) VALUES (?, ?)",
        (tenant_id, name),
    )


def add_user(
    conn: sqlite3.Connection, user: User, password_hash: str
) -> None:
    departments = ",".join(sorted(user.departments))
    conn.execute(
        """
        INSERT INTO users
            (id, tenant_id, email, password_hash, role, departments)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            user.id,
            user.tenant_id,
            user.email,
            password_hash,
            user.role,
            departments,
        ),
    )


def get_user(conn: sqlite3.Connection, user_id: str) -> User | None:
    row = conn.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()

    return _user_from_row(row) if row else None


def get_login_row(
    conn: sqlite3.Connection, email: str
) -> tuple[User, sqlite3.Row] | None:
    row = conn.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,),
    ).fetchone()

    if row is None:
        return None

    return _user_from_row(row), row


def set_login_state(
    conn: sqlite3.Connection,
    user_id: str,
    failed: int,
    locked_until: float,
) -> None:
    conn.execute(
        """
        UPDATE users
        SET failed_logins = ?, locked_until = ?
        WHERE id = ?
        """,
        (failed, locked_until, user_id),
    )


def _access_filter(user: User) -> tuple[str, list]:
    if user.role == "admin":
        return "d.tenant_id = ?", [user.tenant_id]

    departments = sorted(user.readable_departments())
    marks = ",".join("?" for _ in departments)

    return (
        f"d.tenant_id = ? AND d.department IN ({marks})",
        [user.tenant_id, *departments],
    )


def list_documents(
    conn: sqlite3.Connection, user: User
) -> list[sqlite3.Row]:
    condition, params = _access_filter(user)

    return conn.execute(
        f"""
        SELECT d.*
        FROM documents AS d
        WHERE {condition}
        ORDER BY d.id
        """,
        params,
    ).fetchall()


def readable_chunks(
    conn: sqlite3.Connection, user: User, embed_model: str
) -> list[Chunk]:
    condition, params = _access_filter(user)

    rows = conn.execute(
        f"""
        SELECT c.id, c.doc_id, d.title AS doc_title,
               d.department, c.section, c.text, c.embedding
        FROM chunks AS c
        JOIN documents AS d
          ON d.tenant_id = c.tenant_id
         AND d.id = c.doc_id
        WHERE {condition}
          AND c.embed_model = ?
        ORDER BY c.id
        """,
        [*params, embed_model],
    ).fetchall()

    return [
        Chunk(
            id=row["id"],
            doc_id=row["doc_id"],
            doc_title=row["doc_title"],
            department=row["department"],
            section=row["section"],
            text=row["text"],
            embedding=tuple(json.loads(row["embedding"] or "[]")),
        )
        for row in rows
    ]


def corpus_version(conn: sqlite3.Connection, tenant_id: str) -> str:
    rows = conn.execute(
        """
        SELECT id, version, content_hash
        FROM documents
        WHERE tenant_id = ?
        ORDER BY id
        """,
        (tenant_id,),
    ).fetchall()

    content = json.dumps(
        [tuple(row) for row in rows],
        separators=(",", ":"),
    )

    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _audit_hash(
    tenant_id: str,
    actor_id: str,
    action: str,
    detail: str,
    created_at: float,
    prev_hash: str,
) -> str:
    content = json.dumps(
        [
            prev_hash,
            tenant_id,
            actor_id,
            action,
            detail,
            created_at,
        ],
        separators=(",", ":"),
    )
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def add_audit(
    conn: sqlite3.Connection,
    tenant_id: str,
    actor_id: str,
    action: str,
    detail: str,
    now: float,
) -> None:
    previous = conn.execute(
        "SELECT hash FROM audit_log ORDER BY seq DESC LIMIT 1"
    ).fetchone()

    prev_hash = previous["hash"] if previous else ""

    digest = _audit_hash(
        tenant_id, actor_id, action, detail, now, prev_hash
    )

    conn.execute(
        """
        INSERT INTO audit_log
            (tenant_id, actor_id, action, detail, created_at, prev_hash, hash)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (tenant_id, actor_id, action, detail, now, prev_hash, digest),
    )


def verify_audit_chain(conn: sqlite3.Connection) -> bool:
    rows = conn.execute(
        "SELECT * FROM audit_log ORDER BY seq"
    ).fetchall()

    previous_hash = ""

    for row in rows:
        if row["prev_hash"] != previous_hash:
            return False

        expected = _audit_hash(
            row["tenant_id"],
            row["actor_id"],
            row["action"],
            row["detail"],
            row["created_at"],
            previous_hash,
        )

        if row["hash"] != expected:
            return False

        previous_hash = row["hash"]

    return True