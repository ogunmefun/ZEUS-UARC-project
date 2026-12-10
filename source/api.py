# api.py
# FastAPI wrapper around indexer_with_llama_v3.py

import os
import math
import re
import sys
import time
import threading
from typing import List, Dict, Any, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

# ---- Safe import for LlamaIndex Response (version compatible) ----
try:
    # Newer versions
    from llama_index.core.response import Response as LIResponse
except Exception:  # pragma: no cover
    try:
        # Older versions
        from llama_index.core.response.schema import Response as LIResponse
    except Exception:  # pragma: no cover
        LIResponse = None

# ---- Import your existing pipeline code ----
# These come from indexer_with_llama_v3.py
from indexer_with_llama_v3 import (
    DATA_DIR,
    PERSIST_DIR,
    OLLAMA_CONTEXT_WINDOW,
    OLLAMA_KEEP_ALIVE,
    OLLAMA_LLM_TOPK_CAP,
    OLLAMA_NUM_PREDICT,
    OLLAMA_TEMPERATURE,
    OLLAMA_TIMEOUT,
    QUERY_RESPONSE_MODE,
    SIMILARITY_CUTOFF,
    configure_llm,
    _persist_exists,
    _build_index,
    _load_index,
    _qe_from_index,
    _scan_files,
)

# ------------------ Global config / lazy init ------------------

LLM_CHOICE_DEFAULT = os.getenv("PIPELINE_LLM", "ollama")
OPENAI_MODEL_DEFAULT = os.getenv("PIPELINE_OPENAI_MODEL", "gpt-4o-mini")
OLLAMA_MODEL_DEFAULT = os.getenv("PIPELINE_OLLAMA_MODEL", "llama3.2:3b")
API_RELOAD = os.getenv("RITA_API_RELOAD", "").strip().lower() in {"1", "true", "yes", "on"}

_index = None  # cached index object
_index_ready = False
_index_error: Optional[str] = None
_startup_build_action = "pending"
_startup_duration_ms: Optional[int] = None
_document_count = 0
_index_lock = threading.Lock()


def initialize_index() -> Any:
    """
    Load or build the index once at server startup.
    """
    global _index, _index_ready, _index_error, _startup_build_action, _startup_duration_ms, _document_count
    if _index_ready and _index is not None:
        return _index

    with _index_lock:
        if _index_ready and _index is not None:
            return _index

        _startup_build_action = "initializing_index"
        _index_error = None
        t0 = time.perf_counter()
        _document_count = len(_scan_files(DATA_DIR))

        try:
            # Configure LLM once for this process
            configure_llm(
                llm_choice=LLM_CHOICE_DEFAULT,
                openai_model=OPENAI_MODEL_DEFAULT,
                ollama_model=OLLAMA_MODEL_DEFAULT,
            )

            # Load existing index or build a new one
            if _persist_exists():
                _startup_build_action = "loaded_existing_index"
                idx = _load_index()
            else:
                _startup_build_action = "built_new_index"
                idx = _build_index()

            _index = idx
            _index_ready = True
            _startup_duration_ms = int((time.perf_counter() - t0) * 1000)
            return _index
        except Exception as exc:
            _index = None
            _index_ready = False
            _index_error = str(exc)
            _startup_build_action = "startup_failed"
            _startup_duration_ms = int((time.perf_counter() - t0) * 1000)
            raise


def get_index() -> Any:
    """
    Return the cached index only. Queries should never trigger a rebuild.
    """
    if _index_error:
        raise RuntimeError(f"Index startup failed: {_index_error}")
    if _index is None:
        raise RuntimeError("Index is not initialized yet. Wait for startup to finish and try again.")
    return _index


# ------------------ FastAPI setup ------------------

app = FastAPI(
    title="Index Pipeline API",
    version="1.0.0",
    description="API for querying the local document index powered by LlamaIndex.",
)

BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
UI_PATH = os.path.join(BASE_DIR, "ui.html")

# Open CORS for local testing; in production you should restrict origins.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    """Start index preparation once when the API process starts."""
    threading.Thread(target=initialize_index, daemon=True).start()


# ------------------ Pydantic models ------------------

class QueryRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)
    topk: int = Field(default=3, ge=1, le=12)
    answer_only: bool = False  # if True, only return the answer text
    pretty: bool = True        # kept for future use; currently unused


class SourceItem(BaseModel):
    file: Optional[str] = None
    page: Optional[str] = None
    snippet: Optional[str] = None
    score: Optional[float] = None


class QueryResponse(BaseModel):
    answer: str
    sources: List[SourceItem] = []
    meta: Dict[str, Any] = {}


def _is_unusable_answer(text: str) -> bool:
    normalized = (text or "").strip().lower()
    if normalized in {"", "empty response", "(empty response)", "none", "null"}:
        return True
    unusable_markers = [
        "context information is below",
        "given the context information",
        "---------------------",
        "file_path:",
        "page_label:",
    ]
    return any(marker in normalized for marker in unusable_markers)


def _looks_like_raw_snippet_dump(text: str) -> bool:
    normalized = (text or "").strip()
    compact = re.sub(r"\s+", " ", normalized)
    lowered = compact.lower()
    if len(compact) < 260:
        return False
    if compact.count(" - ") >= 6:
        return True
    raw_markers = [
        "context information is below",
        "file_path:",
        "page_label:",
        "page 2 of",
        "page 3 of",
    ]
    return any(marker in lowered for marker in raw_markers)


def _split_sentences(text: str) -> List[str]:
    compact = re.sub(r"\s+", " ", text or "").strip()
    if not compact:
        return []
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", compact) if s.strip()]


def _trim_to_boundary(text: str, limit: int) -> str:
    compact = re.sub(r"\s+", " ", text or "").strip()
    if len(compact) <= limit:
        return compact
    sentence_breaks = [compact.rfind(marker, 0, limit) for marker in [". ", "! ", "? ", "; "]]
    best_sentence_break = max(sentence_breaks)
    if best_sentence_break > int(limit * 0.55):
        return compact[:best_sentence_break + 1].strip()
    whitespace_break = compact.rfind(" ", 0, limit)
    if whitespace_break > int(limit * 0.55):
        return compact[:whitespace_break].strip()
    return compact[:limit].strip()


def _trim_incomplete_tail(text: str) -> str:
    normalized = (text or "").replace("\r", "").strip()
    if not normalized:
        return ""
    lines = normalized.split("\n")
    complete_line_pattern = re.compile(r'[.!?](?:["\'”’\)\]])?$|:$')
    for idx in range(len(lines) - 1, -1, -1):
        line = lines[idx].strip()
        if not line:
            continue
        if complete_line_pattern.search(line):
            break
        shortened = _trim_to_boundary(line, max(48, len(line) - 1)).strip()
        if shortened and complete_line_pattern.search(shortened):
            lines[idx] = shortened
        else:
            lines = lines[:idx]
        break

    compact_lines = [line for line in lines if line.strip()]
    while compact_lines:
        last = compact_lines[-1].strip()
        last_plain = last.lstrip()
        if re.match(r"^\d+\.", last):
            compact_lines.pop()
            continue
        if last_plain.startswith("* Evidence:"):
            if len(compact_lines) >= 2 and re.match(r"^\d+\.", compact_lines[-2].strip()):
                compact_lines = compact_lines[:-2]
                continue
        break

    return "\n".join(compact_lines).strip()


def _clean_brief_sentence(text: str) -> str:
    cleaned = re.sub(r"Page \d+ of \d+\s*", "", text or "", flags=re.IGNORECASE)
    cleaned = cleaned.strip()
    cleaned = re.sub(r"^\s*[A-Z]{3}\d{2}[A-Z]{2}\d+\s*", "", cleaned)
    cleaned = re.sub(r"\b[A-Z]{3}\d{2}[A-Z]{2}\d+\s*", "", cleaned)
    cleaned = re.sub(r"\bProbable Cause and Findings\b", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\bThe National Transportation Safety Board determines the probable cause\(s\) of this accident to be:\b", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"^\s*The National Transportation Safety Board determines the probable cause\(s\) of this accident to be:\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .;-")
    return _trim_to_boundary(cleaned, 320)


def _extract_ranked_sentences(sources: List["SourceItem"], patterns: List[str], limit: int = 5) -> List[str]:
    seen = set()
    ranked = []
    for source in sources:
        for sentence in _split_sentences(source.snippet or ""):
            lowered = sentence.lower()
            if any(pattern in lowered for pattern in patterns):
                sentence = _clean_brief_sentence(sentence)
                if not sentence:
                    continue
                key = sentence.lower()[:220]
                if key not in seen:
                    seen.add(key)
                    ranked.append(sentence)
            if len(ranked) >= limit:
                return ranked
    return ranked


def _build_query_prompt(question: str, compact_retry: bool = False) -> str:
    """Rewrite short or vague prompts into an instruction that asks for direct, actionable answers."""
    clean_question = (question or "").strip()
    lower_question = clean_question.lower()

    if compact_retry:
        return (
            "Use only the retrieved evidence. "
            "Answer in under 180 words. "
            "Use exactly these sections when possible: Direct answer, Ranked findings, Recommended actions. "
            "Keep Ranked findings to at most 3 numbered items and Recommended actions to at most 3 numbered items. "
            f"Question: {clean_question}"
        )

    if any(token in lower_question for token in ["cause", "causes", "accident", "accidents", "top "]):
        return (
            "Answer using only the retrieved evidence. "
            "Return a clear operator briefing with these sections: Direct answer, Ranked findings, Recommended actions. "
            "Give a pinpoint ranked list of the most likely causes or contributing factors. "
            "Use no more than 3 ranked items unless the user explicitly asks for more. "
            "For each item, include a short plain-English explanation and a practical prevention or mitigation step. "
            f"Question: {clean_question}"
        )

    if len(clean_question.split()) <= 6:
        return (
            "Answer directly and concretely using the retrieved evidence. "
            "Return a concise briefing with these sections when possible: Direct answer, Evidence highlights, Recommended actions. "
            "Provide the main finding first, then the most useful supporting details and next-step actions. "
            "Keep the answer short and do not exceed 3 bullets per section. "
            f"Question: {clean_question}"
        )

    return (
        "Use only the retrieved evidence. "
        "Return a structured answer with short section headers when possible. "
        "Lead with the direct answer, then the strongest supporting evidence, then practical actions or implications. "
        "Keep the answer concise and prioritize the 3 strongest findings over long narrative. "
        f"Question: {clean_question}"
    )


def _synthesize_answer_from_sources(question: str, sources: List["SourceItem"]) -> str:
    """Create a readable fallback answer from retrieved snippets when the LLM output is weak."""
    lower_question = question.lower()
    cause_patterns = ["probable cause", "cause", "caused by", "contributing", "factor", "risk"]
    action_patterns = ["prevent", "should", "recommend", "improve", "training", "maintenance", "risk management", "decision-making"]

    cleaned_snippets = []
    for source in sources:
        snippet = re.sub(r"\s+", " ", (source.snippet or "")).strip()
        if snippet and snippet not in cleaned_snippets:
            cleaned_snippets.append(_clean_brief_sentence(snippet) or snippet)

    if not cleaned_snippets:
        return "Insufficient evidence: no qualifying source text was retrieved for this question."

    if any(token in lower_question for token in ["top", "cause", "causes", "accident", "accidents"]):
        cause_lines = _extract_ranked_sentences(sources, cause_patterns, limit=5)
        action_lines = _extract_ranked_sentences(sources, action_patterns, limit=3)
        lines = ["Evidence-only fallback:", "The language model did not provide a usable answer. The excerpts below are retrieved matches, not a verified ranking of accident causes across the corpus.", ""]
        if cause_lines:
            lines.append("Cause-related excerpts:")
            for idx, sentence in enumerate(cause_lines, start=1):
                lines.append(f"{idx}. {sentence}")
        if action_lines:
            lines.extend(["", "Action-related excerpts:"])
            for idx, sentence in enumerate(action_lines, start=1):
                lines.append(f"{idx}. {sentence}")
        if not cause_lines and not action_lines:
            lines.append("Other retrieved excerpts:")
            lines.extend(f"{idx}. {snippet}" for idx, snippet in enumerate(cleaned_snippets[:3], start=1))
        lines.extend(["", "Question analyzed:", question])
        return "\n".join(lines)

    lines = [
        "Evidence-only fallback:",
        "The language model did not provide a usable answer. These retrieved excerpts may help; they are not a verified answer.",
        "",
        "Evidence highlights:"
    ]

    for idx, snippet in enumerate(cleaned_snippets[:3], start=1):
        lines.append(f"{idx}. {snippet}")

    source_files = [source.file for source in sources if source.file]
    if source_files:
        unique_files = []
        for file_path in source_files:
            if file_path not in unique_files:
                unique_files.append(file_path)
        lines.extend([
            "",
            "Primary source files:",
            *[f"- {path}" for path in unique_files[:5]]
        ])

    lines.extend([
        "",
        "Question analyzed:",
        question
    ])

    return "\n".join(lines)


def _current_model_name() -> str:
    if LLM_CHOICE_DEFAULT == "openai":
        return OPENAI_MODEL_DEFAULT
    if LLM_CHOICE_DEFAULT == "ollama":
        return OLLAMA_MODEL_DEFAULT
    return "Ollama"


def _base_runtime_config() -> Dict[str, Any]:
    return {
        "llm_mode": LLM_CHOICE_DEFAULT,
        "model_name": _current_model_name(),
        "query_response_mode": QUERY_RESPONSE_MODE,
        "similarity_cutoff": SIMILARITY_CUTOFF,
        "ollama_temperature": OLLAMA_TEMPERATURE if LLM_CHOICE_DEFAULT == "ollama" else None,
        "ollama_context_window": OLLAMA_CONTEXT_WINDOW if LLM_CHOICE_DEFAULT == "ollama" else None,
        "ollama_num_predict": OLLAMA_NUM_PREDICT if LLM_CHOICE_DEFAULT == "ollama" else None,
        "ollama_keep_alive": OLLAMA_KEEP_ALIVE if LLM_CHOICE_DEFAULT == "ollama" else None,
        "ollama_generation_topk_cap": OLLAMA_LLM_TOPK_CAP if LLM_CHOICE_DEFAULT == "ollama" else None,
        "ollama_timeout_sec": OLLAMA_TIMEOUT if LLM_CHOICE_DEFAULT == "ollama" else None,
        "index_ready": _index_ready,
        "data_dir": DATA_DIR,
        "persist_dir": PERSIST_DIR,
        "document_count": _document_count,
        "startup_action": _startup_build_action,
        "startup_duration_ms": _startup_duration_ms,
        "index_error": _index_error,
        "api_reload": API_RELOAD,
    }


def _extract_source_items(resp: Any, index: Any, question: str, topk: int) -> List[SourceItem]:
    """Collect source snippets from the response first, then fall back to retrieval."""
    source_items: List[SourceItem] = []
    source_nodes = []

    if resp is not None:
        # Only cite nodes supplied to generation, never unrelated supplemental hits.
        source_nodes = list(getattr(resp, "source_nodes", None) or [])

    if resp is None:
        try:
            retriever = index.as_retriever(similarity_top_k=topk)
            retrieved_nodes = list(retriever.retrieve(question) or [])
            source_nodes.extend(retrieved_nodes)
        except Exception as exc:
            raise RuntimeError("Evidence retrieval unavailable") from exc

    seen_keys = set()
    for sn in source_nodes:
        meta: Dict[str, Any] = getattr(sn, "metadata", {}) or {}
        node = getattr(sn, "node", None)
        node_meta: Dict[str, Any] = getattr(node, "metadata", {}) or {}
        merged_meta = {**node_meta, **meta}
        raw_score = getattr(sn, "score", None)
        try:
            score = float(raw_score) if raw_score is not None else None
        except (TypeError, ValueError, OverflowError):
            continue
        if score is not None and not math.isfinite(score):
            continue
        if SIMILARITY_CUTOFF > 0 and (score is None or score < SIMILARITY_CUTOFF):
            continue

        text_attr = ""
        if hasattr(sn, "get_text") and callable(sn.get_text):
            text_attr = sn.get_text() or ""
        elif node is not None and hasattr(node, "get_content") and callable(node.get_content):
            text_attr = node.get_content() or ""
        else:
            text_attr = getattr(sn, "text", "") or getattr(node, "text", "") or ""

        item = SourceItem(
            file=merged_meta.get("file_path")
            or merged_meta.get("file_name")
            or merged_meta.get("source"),
            page=str(
                merged_meta.get("page_label") if merged_meta.get("page_label") is not None
                else merged_meta.get("page") if merged_meta.get("page") is not None else ""
            ).strip() or None,
            snippet=_trim_to_boundary(text_attr, 700) or None,
            score=float(score) if score is not None else None,
        )

        if not item.snippet:
            continue
        dedupe_key = (
            item.file or "",
            item.page or "",
            item.snippet or "",
        )
        if dedupe_key in seen_keys:
            continue
        seen_keys.add(dedupe_key)
        source_items.append(
            item
        )
        if len(source_items) >= topk:
            break

    return source_items


def _finalize_answer_text(index: Any, response_obj: Any, question: str, topk: int, sources: List[SourceItem]) -> tuple[str, str]:
    if not sources:
        return "Insufficient evidence: no qualifying generation sources were retrieved for this question.", "insufficient_evidence"
    answer_text = _trim_incomplete_tail(str(response_obj).strip())
    if _is_unusable_answer(answer_text):
        return _synthesize_answer_from_sources(question, sources), "evidence_synthesis_fallback"
    return answer_text, "llm_answer"


def _retrieve_only_answer(index: Any, question: str, topk: int, reason: str, elapsed_ms: Optional[int] = None, answer_only: bool = False) -> QueryResponse:
    sources = _extract_source_items(None, index, question, topk)
    answer_text = _synthesize_answer_from_sources(question, sources)
    meta = {
        "answer_mode": "retrieval_rescue_fallback" if sources else "insufficient_evidence",
        "llm_mode": LLM_CHOICE_DEFAULT,
        "model_name": _current_model_name(),
        "query_response_mode": QUERY_RESPONSE_MODE,
        "similarity_cutoff": SIMILARITY_CUTOFF,
        "topk": topk,
        "rewritten_query": _build_query_prompt(question),
        "source_count": len(sources),
        "fallback_reason": reason,
        "timings_ms": {"query_total": elapsed_ms} if elapsed_ms is not None else {},
    }
    return QueryResponse(answer=answer_text, sources=[] if answer_only else sources, meta=meta)


def _is_retryable_ollama_error(message: str) -> bool:
    lowered = (message or "").lower()
    if LLM_CHOICE_DEFAULT != "ollama":
        return False
    retry_markers = [
        "timed out",
        "timeout",
        "requires more system memory",
        "not enough memory",
        "context length",
    ]
    return any(marker in lowered for marker in retry_markers)


def _generation_topk(topk: int) -> int:
    if LLM_CHOICE_DEFAULT != "ollama":
        return topk
    return max(1, min(topk, OLLAMA_LLM_TOPK_CAP))


# ------------------ Routes ------------------

@app.get("/health")
def health():
    """Simple health check."""
    return {"status": "ok", **_base_runtime_config()}


@app.get("/config")
def config():
    """Expose active runtime configuration for the UI."""
    return _base_runtime_config()


@app.get("/debug")
def debug():
    """Expose a richer debug view for local inspection."""
    return {
        "status": "ok",
        "runtime": _base_runtime_config(),
        "paths_exist": {
            "data_dir": os.path.exists(DATA_DIR),
            "persist_dir": os.path.exists(PERSIST_DIR),
            "persist_index": _persist_exists(),
        },
    }


@app.get("/")
def home():
    """Serve the local UI from the same app for a simpler startup flow."""
    if not os.path.exists(UI_PATH):
        raise HTTPException(status_code=404, detail="ui.html not found.")
    return FileResponse(UI_PATH)


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest):
    """Run a natural language query against the index."""
    question = (req.question or "").strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        request_started = time.perf_counter()
        try:
            index = get_index()
        except RuntimeError as e:
            raise HTTPException(status_code=503, detail=str(e))
        query_text = _build_query_prompt(question)
        retrieval_started = time.perf_counter()
        generation_topk = _generation_topk(req.topk)
        qe = _qe_from_index(index, topk=generation_topk)
        retry_reason = None
        try:
            resp = qe.query(query_text)
        except Exception as llm_error:
            retry_reason = str(llm_error)
            if _is_retryable_ollama_error(retry_reason) and generation_topk > 1:
                generation_topk = 1
                qe = _qe_from_index(index, topk=generation_topk)
                query_text = _build_query_prompt(question, compact_retry=True)
                try:
                    resp = qe.query(query_text)
                except Exception as retry_error:
                    elapsed_ms = int((time.perf_counter() - request_started) * 1000)
                    return _retrieve_only_answer(index, question, req.topk, str(retry_error), elapsed_ms=elapsed_ms, answer_only=req.answer_only)
            else:
                elapsed_ms = int((time.perf_counter() - request_started) * 1000)
                return _retrieve_only_answer(index, question, req.topk, retry_reason, elapsed_ms=elapsed_ms, answer_only=req.answer_only)
        llm_elapsed_ms = int((time.perf_counter() - retrieval_started) * 1000)

        sources = _extract_source_items(resp, index, question, req.topk)

        answer_text, answer_mode = _finalize_answer_text(index, resp, question, req.topk, sources)

        # If caller wants only the answer, return early
        meta = {
            "answer_mode": answer_mode,
            "llm_mode": LLM_CHOICE_DEFAULT,
            "model_name": _current_model_name(),
            "query_response_mode": QUERY_RESPONSE_MODE,
            "similarity_cutoff": SIMILARITY_CUTOFF,
            "topk": req.topk,
            "generation_topk": generation_topk,
            "rewritten_query": query_text,
            "source_count": len(sources),
            "generation_retry_reason": retry_reason,
            "timings_ms": {
                "query_total": int((time.perf_counter() - request_started) * 1000),
                "engine_query": llm_elapsed_ms,
            },
        }
        if req.answer_only:
            return QueryResponse(answer=answer_text, sources=[], meta=meta)

        return QueryResponse(answer=answer_text, sources=sources, meta=meta)

    except HTTPException:
        raise  # re-raise cleanly
    except Exception as e:
        # In dev, you might print/log e for debugging
        raise HTTPException(status_code=500, detail=f"Query failed: {e}")


# Optional: allow running directly with `python api.py`
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=API_RELOAD)
