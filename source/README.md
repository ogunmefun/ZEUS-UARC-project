# Historical source snapshot | ZEUS UARC research

This historical implementation belongs to the research lineage of ZEUS, developed for the United States Air Force research audience through UARC.

> **Archive, not the current ZEUS application.** The files in this directory represent the original document-questioning system retained for recovery and research comparison. The final integrated application uses a different local server, three retrieval modes, LlamaIndex parent–child relationships, a research notebook and a redesigned browser interface. For the current architecture and launch procedure, see the [project overview](../README.md), [architecture](../docs/ARCHITECTURE.md) and [release record](../docs/RELEASE.md). Do not use the instructions below to start the final presentation candidate.

The original manual is preserved below without changes to its technical instructions.

---

# RITA Project

This project is a local document-questioning system built from three main parts:

- `indexer_with_llama_v3.py`: builds and queries the document index
- `api.py`: runs a FastAPI server for the browser UI
- `ui.html`: the web interface served by the API

This README is a practical user manual for running and using the project.

## What This Project Does

The app indexes documents from your local storage, then lets you ask natural-language questions about them through a browser interface.

The general flow is:

1. The indexer reads and embeds your documents.
2. The API loads or builds that index.
3. The UI sends your question to the API.
4. The API returns an answer and matching source snippets.

## Project Files

- `api.py`
  Runs the local server at `http://127.0.0.1:8000`

- `indexer_with_llama_v3.py`
  Handles indexing, retrieval, fallback answers, and CLI tools

- `ui.html`
  The browser-based interface

## Important Data Paths

The indexer is currently configured to use these folders:

- `DATA_DIR = C:\Users\mideo\Documents\index_storage\extracted`
- `PERSIST_DIR = C:\Users\mideo\Documents\index_storage\_indices\extracted`

That means:

- your source documents should be in `C:\Users\mideo\Documents\index_storage\extracted`
- the saved index is written to `C:\Users\mideo\Documents\index_storage\_indices\extracted`

If you want to use different folders, you now have two options:

- edit the defaults in `indexer_with_llama_v3.py`
- or set environment variables before launch

Supported environment variables:

- `RITA_DATA_DIR`
- `RITA_PERSIST_DIR`
- `PIPELINE_LLM`
- `PIPELINE_OPENAI_MODEL`
- `PIPELINE_OLLAMA_MODEL`
- `PIPELINE_OLLAMA_TIMEOUT`
- `PIPELINE_OLLAMA_TEMPERATURE`
- `PIPELINE_OLLAMA_CONTEXT_WINDOW`
- `RITA_SIMILARITY_CUTOFF`
- `RITA_QUERY_RESPONSE_MODE`
- `RITA_API_RELOAD`

## Requirements

You need:

- Python 3.11 or similar recent Python version
- Ollama installed locally
- the Ollama model `llama3.2:3b` pulled locally
- the Python packages used by FastAPI, Uvicorn, LlamaIndex, and embeddings
- your document folder populated with supported files
- about 12 GB free disk space recommended for the app and local model
- about 16 GB RAM recommended for smoother local LLM use
- about 4 GB of free available memory at query time for `llama3.2:3b`

Supported file types in the indexer include:

- `.pdf`
- `.txt`
- `.md`
- `.docx`
- `.csv`
- `.json`

## How To Start The Website

Open PowerShell and run:

```powershell
cd "C:\Users\mideo\Downloads\RIta project"
ollama pull llama3.2:3b
python api.py
```

If the server starts correctly, you should see something similar to:

```text
Uvicorn running on http://127.0.0.1:8000
```

Then open this in your browser:

`http://127.0.0.1:8000`

Important:

- Keep that terminal window open while using the website
- if the terminal closes, the website will stop working
- if the browser says `refused to connect`, the server is not running

## First Startup Behavior

On first run, the app may take a long time because it may:

- load documents
- parse files
- generate embeddings
- build the persisted index

This is normal for large document collections.

Later runs should be faster if the persisted index already exists.

## How To Use The Website

1. Start the server with `python api.py`
2. Open `http://127.0.0.1:8000`
3. Type a question into the query box
4. Choose a `TopK` value
5. Click `Run with Ollama`

You can also use:

- `Ctrl + Enter` to submit the question from the text area
- the built-in prompt buttons to quickly fill sample questions
- recent-query history in the browser
- copy buttons for answers and sources
- source filtering by filename in the evidence deck
- answer mode chips that show whether the response came from the LLM or a fallback path

## How To Ask Better Questions

You will usually get stronger results when your question is specific.

Good examples:

- `Summarize the most important findings across the indexed reports.`
- `What recurring causes appear most often in these reports?`
- `Find the strongest evidence related to safety failures.`
- `What practical prevention lessons can be extracted from these documents?`

Weaker examples:

- `tell me stuff`
- `what is this`
- `anything important?`

## Understanding TopK

`TopK` controls how many retrieved matches the system considers.

- lower `TopK` can make answers more focused
- higher `TopK` can make answers broader

Typical values:

- `1` to `2` for the best chance of a direct Ollama answer
- `3` to `5` when you want a broader evidence sweep and can accept more fallback usage

## Retrieval Tuning

The query engine also supports retrieval tuning through environment variables.

- `RITA_SIMILARITY_CUTOFF`
  Lower values allow more retrieved evidence through. Higher values are stricter.

- `RITA_QUERY_RESPONSE_MODE`
  Controls the synthesis mode used by LlamaIndex. The current default is `compact`.

Example:

```powershell
$env:RITA_SIMILARITY_CUTOFF="0.18"
$env:RITA_QUERY_RESPONSE_MODE="compact"
$env:PIPELINE_OLLAMA_TIMEOUT="60"
$env:PIPELINE_OLLAMA_TEMPERATURE="0.1"
$env:PIPELINE_OLLAMA_CONTEXT_WINDOW="2048"
python api.py
```

If answers feel too empty but sources look good, try lowering `RITA_SIMILARITY_CUTOFF`.

## API Utility Routes

The API now exposes lightweight inspection routes:

- `/health`
  Health plus index readiness and runtime summary

- `/config`
  Active runtime configuration for the UI

- `/debug`
  Extended runtime and path diagnostics

The main query route `/query` now also returns metadata including:

- answer mode
- source count
- timing information
- active model name

## Why You Might See Empty Or Weak Answers

Possible reasons:

- the server is not running
- the index is still building
- the selected LLM returns an empty response
- retrieval is too strict for the current question
- the underlying documents do not contain strong matches

This project now includes an API-side fallback so that if the model returns blank text, the system can still return stitched source snippets instead of nothing.

## Troubleshooting

### Browser says `127.0.0.1 refused to connect`

Cause:

- `api.py` is not currently running

Fix:

```powershell
cd "C:\Users\mideo\Downloads\RIta project"
python api.py
```

Then refresh the browser.

### The UI loads but answers are empty

Possible causes:

- the query did not retrieve enough useful text
- the model response was blank
- the corpus may not match the question

Things to try:

- ask a more specific question
- increase `TopK`
- verify that your documents are really in `DATA_DIR`
- verify that the index built successfully

### The app spends a long time on `Generating embeddings`

Cause:

- it is building the index for many files

Fix:

- wait for the first build to finish
- later runs should be faster if the index is already saved

### The server starts, then stops

If you see CLI-style output such as:

- `Building index`
- `Empty Response`
- `All done in ...`

that means you are likely running the indexer flow instead of keeping the FastAPI web server active.

Make sure you start:

```powershell
python api.py
```

and not the indexer by itself unless you intentionally want CLI behavior.

### The server reloads more than expected during development

By default, API reload mode is now off for cleaner startup.

If you want auto-reload while editing:

```powershell
$env:RITA_API_RELOAD="true"
python api.py
```

## Running The Indexer Directly

You can also use `indexer_with_llama_v3.py` directly from the terminal.

Examples:

```powershell
python indexer_with_llama_v3.py --list
python indexer_with_llama_v3.py --stats
python indexer_with_llama_v3.py --query "Summarize the most important themes" --topk 5
python indexer_with_llama_v3.py --query "What are the top safety issues?" --topk 8 --answer-only
```

Useful flags include:

- `--list`
- `--stats`
- `--query`
- `--topk`
- `--answer-only`
- `--fast`
- `--load-only`
- `--rebuild`
- `--summarize-file`
- `--grep`

## LLM Modes

The API currently defaults to:

- `PIPELINE_LLM=ollama`
- `PIPELINE_OLLAMA_MODEL=llama3.2:3b`

That means it is configured to use your local Ollama runtime by default.

The script also supports:

- `ollama`
- `openai`

If you want stronger answers, you may want to switch to a better model setup later.

## Typical Workflow

1. Put your files in `DATA_DIR`
2. Start the API with `python api.py`
3. Wait for indexing if needed
4. Open `http://127.0.0.1:8000`
5. Ask questions in the UI
6. Review the answer and evidence deck

## Notes For Future Editing

If you want to customize the project:

- edit `ui.html` to change the website design
- edit `api.py` to change API behavior
- edit `indexer_with_llama_v3.py` to change indexing, retrieval, or document paths

## Quick Start

```powershell
cd "C:\Users\mideo\Downloads\RIta project"
python api.py
```

Open:

`http://127.0.0.1:8000`

## Sendable Package Files

The project now includes packaging helpers so you can send it more easily:

- `requirements.txt`
  Python dependencies for the project

- `launch_rita.bat`
  Creates a virtual environment, installs dependencies, and starts the API

- `package_for_send.ps1`
  Builds a zip file you can send to someone else

## How To Build A Sendable Zip

From PowerShell:

```powershell
cd "C:\Users\mideo\Downloads\RIta project"
.\package_for_send.ps1
```

This creates a zip in:

`C:\Users\mideo\Downloads\RIta project\dist\RITA-send-package.zip`

## How The Recipient Should Run It

After unzipping on another machine:

1. Install Python 3.11 or newer
2. Put the recipient's documents in a folder
3. If needed, set:
   - `RITA_DATA_DIR`
   - `RITA_PERSIST_DIR`
4. Run `launch_rita.bat`
5. Open `http://127.0.0.1:8000`

## Example PowerShell Environment Setup

```powershell
$env:RITA_DATA_DIR="C:\Users\YourName\Documents\index_storage\extracted"
$env:RITA_PERSIST_DIR="C:\Users\YourName\Documents\index_storage\_indices\extracted"
$env:PIPELINE_LLM="ollama"
$env:PIPELINE_OLLAMA_MODEL="llama3.2:3b"
python api.py
```
