# mllm-doc-weaver

A lightweight toolkit to turn mixed multimodal notes (text / image captions / table summaries) into a searchable context index for early-stage Multimodal RAG research.

## Why this repo

Recent multimodal demos often focus on model calls, but less on how to structure context before retrieval. This project isolates the "context weaving" layer:

- normalize chunks from different modalities
- keep source metadata for traceability
- run quick lexical retrieval as a baseline

## Features

- tiny `ChunkStore` abstraction with JSON import/export
- modality-aware retrieval scoring (`text`, `image`, `table`)
- CLI for indexing and searching
- example dataset for quick experiments

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .

doc-weaver index --input examples/sample_docs.json --output demo_index.json
doc-weaver search --index demo_index.json --query "ablation latency" --top-k 3
```

## Project layout

- `src/mllm_doc_weaver/store.py`: core chunk model and retriever
- `src/mllm_doc_weaver/cli.py`: command line entrypoint
- `examples/sample_docs.json`: multimodal toy data
- `tests/test_store.py`: minimal retrieval test

## Roadmap

- add hybrid sparse+dense retrieval option
- add PDF parser adapters
- add reranker hooks for VLM-based relevance checks

## Acknowledgements

This repo is inspired by public multimodal RAG demos and lightweight agent kernels in the community, then rewritten into an independent minimal research scaffold.
