from mllm_doc_weaver.store import build_store_from_records


def test_search_hits_table_for_ablation_query() -> None:
    records = [
        {"chunk_id": "t1", "modality": "table", "text": "ablation results with accuracy 91", "source": "tbl"},
        {"chunk_id": "x1", "modality": "text", "text": "background motivation", "source": "txt"},
    ]
    store = build_store_from_records(records)
    top = store.search("ablation accuracy", k=1)
    assert len(top) == 1
    assert top[0].chunk_id == "t1"
