"""Offline API regression tests. Run from source: python -m unittest discover -s tests -v"""
import importlib.util
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch

from pydantic import ValidationError

# Isolate API logic from embedding downloads, index files and Ollama.
pipeline = types.ModuleType("indexer_with_llama_v3")
for name, value in {
    "DATA_DIR": "unused", "PERSIST_DIR": "unused",
    "OLLAMA_CONTEXT_WINDOW": 2048, "OLLAMA_KEEP_ALIVE": "15m",
    "OLLAMA_LLM_TOPK_CAP": 2, "OLLAMA_NUM_PREDICT": 224,
    "OLLAMA_TEMPERATURE": 0.1, "OLLAMA_TIMEOUT": 60,
    "QUERY_RESPONSE_MODE": "compact", "SIMILARITY_CUTOFF": 0.18,
}.items():
    setattr(pipeline, name, value)
for name in ("configure_llm", "_persist_exists", "_build_index",
             "_load_index", "_qe_from_index", "_scan_files"):
    setattr(pipeline, name, lambda *args, **kwargs: None)

spec = importlib.util.spec_from_file_location(
    "rita_api_under_test", Path(__file__).resolve().parents[1] / "api.py"
)
api = importlib.util.module_from_spec(spec)
with patch.dict(sys.modules, {"indexer_with_llama_v3": pipeline,
                              spec.name: api}):
    spec.loader.exec_module(api)


def node(score, snippet="A report documents a runway inspection."):
    return types.SimpleNamespace(
        score=score, metadata={"file_name": "report.pdf", "page_label": "2"},
        get_text=lambda: snippet
    )


class EvidenceTests(unittest.TestCase):
    def test_request_bounds(self):
        for k in (0, -1, 13, 999999):
            with self.subTest(k=k), self.assertRaises(ValidationError):
                api.QueryRequest(question="test", topk=k)
        for question in ("", "x" * 4001):
            with self.assertRaises(ValidationError):
                api.QueryRequest(question=question)
        self.assertEqual(api.QueryRequest(question="test", topk=12).topk, 12)

    def test_generation_sources_not_augmented(self):
        class Index:
            def as_retriever(self, **kwargs):
                raise AssertionError("Unexpected supplemental retrieval")
        response = types.SimpleNamespace(source_nodes=[node(0.8)])
        sources = api._extract_source_items(response, Index(), "test", 3)
        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0].page, "2")

    def test_rescue_obeys_cutoff(self):
        retriever = types.SimpleNamespace(
            retrieve=lambda q: [node(0.05), node(None), node(0.18), node(0.8, "")]
        )
        index = types.SimpleNamespace(as_retriever=lambda **kw: retriever)
        sources = api._extract_source_items(None, index, "test", 12)
        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0].score, 0.18)

    def test_no_sources_means_abstention(self):
        answer, mode = api._finalize_answer_text(None, "Invented claim.", "test", 3, [])
        self.assertEqual(mode, "insufficient_evidence")
        self.assertIn("Insufficient evidence", answer)
        self.assertNotIn("Invented", answer)

    def test_cause_fallback_does_not_invent_cause(self):
        sources = [api.SourceItem(file="report.pdf", snippet="A runway inspection occurred.", score=0.8)]
        answer = api._synthesize_answer_from_sources("What are the top causes?", sources)
        self.assertIn("not a verified ranking", answer)
        self.assertIn("runway inspection", answer.lower())
        self.assertNotIn("recurring operational", answer)

    def test_blank_generation_uses_same_evidence(self):
        sources = [api.SourceItem(file="report.pdf", snippet="A runway inspection occurred.", score=0.8)]
        answer, mode = api._finalize_answer_text(None, "", "test", 3, sources)
        self.assertEqual(mode, "evidence_synthesis_fallback")
        self.assertIn("runway inspection", answer.lower())

    def test_valid_dash_separated_prose_is_not_discarded(self):
        prose = "The report records the following observations - " + "a documented observation - " * 12 + "final observation."
        sources = [api.SourceItem(file="report.pdf", snippet="A report.", score=0.8)]
        answer, mode = api._finalize_answer_text(None, prose, "test", 3, sources)
        self.assertEqual(mode, "llm_answer")
        self.assertEqual(answer, prose)

    def test_nonfinite_and_malformed_scores_are_rejected(self):
        response = types.SimpleNamespace(source_nodes=[
            node(float("inf")), node(float("nan")), node("invalid"), node(0.8)
        ])
        sources = api._extract_source_items(response, None, "test", 12)
        self.assertEqual(len(sources), 1)
        self.assertEqual(sources[0].score, 0.8)

    def test_page_zero_is_preserved(self):
        source = node(0.8)
        source.metadata["page_label"] = 0
        response = types.SimpleNamespace(source_nodes=[source])
        self.assertEqual(api._extract_source_items(response, None, "test", 3)[0].page, "0")

    def test_rescue_honors_answer_only(self):
        retriever = types.SimpleNamespace(retrieve=lambda q: [node(0.8)])
        index = types.SimpleNamespace(as_retriever=lambda **kw: retriever)
        result = api._retrieve_only_answer(index, "test", 3, "model unavailable", answer_only=True)
        self.assertEqual(result.sources, [])
        self.assertEqual(result.meta["source_count"], 1)

    def test_retrieval_failure_is_not_empty_evidence(self):
        def broken(**kwargs):
            raise RuntimeError("offline")
        index = types.SimpleNamespace(as_retriever=broken)
        with self.assertRaisesRegex(RuntimeError, "Evidence retrieval unavailable"):
            api._extract_source_items(None, index, "test", 3)


if __name__ == "__main__":
    unittest.main()
