"""Local SQLite memory with explicit scopes and basic keyword retrieval."""

from __future__ import annotations

import json
import sqlite3
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class MemoryRecord:
    id: str
    scope: str
    content: str
    created_at: float
    metadata: dict[str, Any]


class MemoryStore:
    """Simple local store. Keyword matching is a starter backend, not semantic search."""

    def __init__(self, path: str | Path = "aos-memory.sqlite3") -> None:
        self.path = str(path)
        self._db = sqlite3.connect(self.path)
        self._db.execute(
            """CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY, scope TEXT NOT NULL, content TEXT NOT NULL,
                created_at REAL NOT NULL, metadata TEXT NOT NULL
            )"""
        )
        self._db.execute("CREATE INDEX IF NOT EXISTS idx_memories_scope ON memories(scope)")
        self._db.commit()

    def add(
        self, content: str, *, scope: str = "default", metadata: dict[str, Any] | None = None
    ) -> MemoryRecord:
        if not content.strip() or not scope.strip():
            raise ValueError("Memory content and scope must not be empty")
        record = MemoryRecord(
            id=str(uuid.uuid4()),
            scope=scope,
            content=content,
            created_at=time.time(),
            metadata=metadata or {},
        )
        self._db.execute(
            "INSERT INTO memories VALUES (?, ?, ?, ?, ?)",
            (record.id, record.scope, record.content, record.created_at, json.dumps(record.metadata)),
        )
        self._db.commit()
        return record

    def search(self, query: str, *, scope: str | None = None, limit: int = 10) -> list[MemoryRecord]:
        if limit < 1:
            raise ValueError("limit must be positive")
        sql = "SELECT id, scope, content, created_at, metadata FROM memories"
        params: list[Any] = []
        clauses: list[str] = []
        if scope is not None:
            clauses.append("scope = ?")
            params.append(scope)
        terms = [term.lower() for term in query.split() if term.strip()]
        if terms:
            clauses.append("(" + " OR ".join("lower(content) LIKE ?" for _ in terms) + ")")
            params.extend(f"%{term}%" for term in terms)
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY created_at DESC LIMIT ?"
        params.append(limit)
        rows = self._db.execute(sql, params).fetchall()
        return [MemoryRecord(r[0], r[1], r[2], r[3], json.loads(r[4])) for r in rows]

    def delete(self, memory_id: str) -> bool:
        cursor = self._db.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
        self._db.commit()
        return cursor.rowcount > 0

    def close(self) -> None:
        self._db.close()

    def __enter__(self) -> "MemoryStore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
