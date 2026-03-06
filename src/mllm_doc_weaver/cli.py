from __future__ import annotations

import argparse
import json
from pathlib import Path

from .store import build_store_from_records, ChunkStore


def cmd_index(input_path: Path, output_path: Path) -> None:
    records = json.loads(input_path.read_text(encoding="utf-8"))
    store = build_store_from_records(records)
    output_path.write_text(store.to_json(), encoding="utf-8")
    print(f"indexed {len(records)} chunks -> {output_path}")


def cmd_search(index_path: Path, query: str, top_k: int) -> None:
    store = ChunkStore.from_json(index_path.read_text(encoding="utf-8"))
    for item in store.search(query, k=top_k):
        print(f"[{item.modality}] {item.chunk_id} | {item.source}")
        print(f"  {item.text}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build/search a simple multimodal context index.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_index = sub.add_parser("index")
    p_index.add_argument("--input", required=True, type=Path)
    p_index.add_argument("--output", required=True, type=Path)

    p_search = sub.add_parser("search")
    p_search.add_argument("--index", required=True, type=Path)
    p_search.add_argument("--query", required=True)
    p_search.add_argument("--top-k", type=int, default=5)

    args = parser.parse_args()
    if args.command == "index":
        cmd_index(args.input, args.output)
    elif args.command == "search":
        cmd_search(args.index, args.query, args.top_k)


if __name__ == "__main__":
    main()
