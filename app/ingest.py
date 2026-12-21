"""Validate and save policy documents with embeddings."""

import hashlib
import json
import re

from app.chunking import chunk_document
from app.domain import Invalid
from app.repo import add_audit


SAFE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,60}$")


def parse_front_matter(raw: str) -> tuple[dict[str, str], str]:
    """Read simple YAML-style front matter from a Markdown document."""

    lines = raw.splitlines()

    if not lines or lines[0].strip() != "---":
        raise Invalid("Missing front matter")

    try:
        end = lines.index("---", 1)
    except ValueError:
        raise Invalid("Invalid front matter")

    meta = {}

    for line in lines[1:end]:
        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()

    body = "\n".join(lines[end + 1:]).strip()

    if not meta.get("title") or not meta.get("department"):
        raise Invalid("Title and department are required")

    return meta, body


def ingest_document(
    db,
    embedder,
    tenant_id: str,
    actor_id: str,
    doc_id: str,
    title: str,
    department: str,
    body: str,
    now: float,
) -> str:
    """Save a document and its chunks without duplicate processing."""

    # 1. Validate input
    if not isinstance(doc_id, str) or not SAFE_ID.fullmatch(doc_id):
        raise Invalid("Invalid document ID")

    if not title or not title.strip():
        raise Invalid("Title is required")

    if not department or not department.strip():
        raise Invalid("Department is required")

    title = title.strip()
    department = department.strip()

    # 2. Split document into chunks
    pieces = chunk_document(body)

    if not pieces:
        raise Invalid("Document body cannot be empty")

    # 3. Generate content hash
    content = json.dumps(
        [title, department, body, embedder.name],
        separators=(",", ":"),
    )

    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()

    # 4. Check existing document inside a read transaction
    with db.session() as conn:
        old = conn.execute(
            """
            SELECT content_hash, version
            FROM documents
            WHERE tenant_id = ? AND id = ?
            """,
            (tenant_id, doc_id),
        ).fetchone()

    if old and old["content_hash"] == digest:
        return "unchanged"

    # 5. Generate embeddings OUTSIDE the database transaction
    texts = [
        f"{title}. {section}. {text}"
        for section, text in pieces
    ]

    vectors = embedder.embed(texts, "document")

    if len(vectors) != len(pieces):
        raise Invalid("Embedding count does not match chunks")

    # 6. Save document, chunks and audit log in one transaction
    version = old["version"] + 1 if old else 1

    with db.session(write=True) as conn:

        # Delete old document; its chunks are removed by CASCADE.
        if old:
            conn.execute(
                """
                DELETE FROM documents
                WHERE tenant_id = ? AND id = ?
                """,
                (tenant_id, doc_id),
            )

        conn.execute(
            """
            INSERT INTO documents
                (tenant_id, id, title, department, version,
                 content_hash, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                tenant_id,
                doc_id,
                title,
                department,
                version,
                digest,
                now,
            ),
        )

        for (section, text), vector in zip(
            pieces, vectors, strict=True
        ):
            conn.execute(
                """
                INSERT INTO chunks
                    (tenant_id, doc_id, section, text,
                     embedding, embed_model)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    tenant_id,
                    doc_id,
                    section,
                    text,
                    json.dumps(vector),
                    embedder.name,
                ),
            )

        add_audit(
            conn,
            tenant_id,
            actor_id,
            "document_saved",
            doc_id,
            now,
        )

    return "updated" if old else "created"