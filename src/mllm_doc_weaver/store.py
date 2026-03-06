from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List
import json
import math
import re

TOKEN_RE = re.compile(r"[a-zA-Z0-9_]+")


@dataclass
class Chunk:
    chunk_id: str
    modality: str
    text: str
    source: str
    metadata: Dict[str, str] = field(default_factory=dict)


class ChunkStore:
    """In-memory chunk store with simple lexical ranking for quick experiments."""

    def __init__(self) -> None:
        self._chunks: List[Chunk] = []

    def add(self, chunk: Chunk) -> None:
        self._chunks.append(chunk)

    def extend(self, chunks: Iterable[Chunk]) -> None:
        for chunk in chunks:
            self.add(chunk)

    def to_json(self) -> str:
        return json.dumps([c.__dict__ for c in self._chunks], ensure_ascii=False, indent=2)

    @classmethod
    def from_json(cls, text: str) -> "ChunkStore":
        data = json.loads(text)
        store = cls()
        for row in data:
            store.add(Chunk(**row))
        return store

    def search(self, query: str, k: int = 5) -> List[Chunk]:
        query_tokens = self._tokens(query)
        if not query_tokens:
            return []

        scored = []
        for chunk in self._chunks:
            score = self._score(query_tokens, chunk)
            if score > 0:
                scored.append((score, chunk))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for item in scored[:k]]

    def _score(self, query_tokens: List[str], chunk: Chunk) -> float:
        text_tokens = self._tokens(chunk.text)
        if not text_tokens:
            return 0.0

        overlap = len(set(query_tokens) & set(text_tokens))
        if overlap == 0:
            return 0.0

        tf = overlap / math.sqrt(len(text_tokens))
        modality_boost = {
            "image": 1.1,
            "table": 1.15,
            "text": 1.0,
        }.get(chunk.modality, 1.0)
        return tf * modality_boost

    @staticmethod
    def _tokens(text: str) -> List[str]:
        return [tok.lower() for tok in TOKEN_RE.findall(text)]


def build_store_from_records(records: Iterable[dict]) -> ChunkStore:
    store = ChunkStore()
    for idx, record in enumerate(records):
        store.add(
            Chunk(
                chunk_id=record.get("chunk_id", f"chunk-{idx}"),
                modality=record.get("modality", "text"),
                text=record.get("text", ""),
                source=record.get("source", "unknown"),
                metadata=record.get("metadata", {}),
            )
        )
    return store
