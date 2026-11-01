# RITA Full Portable User Manual

This is the full self-contained Windows package for RITA.

It includes:

- the portable app
- the bundled runtime
- a copy of the source documents
- a replica of the saved index

The user still needs Ollama installed because answers are generated locally with Ollama.

## What The User Needs

- Windows 10 or Windows 11
- Ollama installed
- The Ollama model `llama3.2:3b` pulled locally
- About 25 GB free disk space recommended
- About 16 GB RAM recommended, with more being better for local LLM use
- About 4 GB of free available memory at query time for `llama3.2:3b`

They do not need:

- Python
- the original codebase
- a separate document copy
- a separate saved index copy

## Quick Start

1. Download the full zip file.
2. Extract it completely.
3. Make sure Ollama is installed.
4. Open a terminal and run:
   `ollama pull llama3.2:3b`
5. Open the extracted `RITA_Full_Sendable_Package` folder.
6. Double-click `RUN_PORTABLE.bat`.
7. Wait for startup and browser launch.
8. Use the site at `http://127.0.0.1:8000`.
9. Keep `TopK` between `1` and `2` if you want the strongest chance of a direct Ollama answer.

## What To Expect On Startup

This full package is designed to load the bundled saved index instead of rebuilding it.

Typical cold start:

- server reachable in roughly 30 to 120 seconds
- index ready shortly after that

If the computer is slow or under heavy load, startup can still take longer.

## Storage Guidance

The full zip is large because it contains the app, the runtime, the source documents, and the saved index.

Recommended free space:

- about 25 GB free before extracting
- more if the user also stores extra Ollama models

## Important Handling Rules

- Do not rename files inside this package
- Do not move files while the app is running
- Do not edit the bundled `index_storage` unless you intentionally want to change the corpus

If the user wants to experiment, they should duplicate the whole package folder first and work from the copy.

## Troubleshooting

### `No module named 'llama_index.llms.ollama'`

That means an outdated portable build is being used. Replace it with the latest rebuilt full package.

### Page loads but queries fail

Check that Ollama is installed and the `llama3.2:3b` model is available locally.

### Ollama reports a memory error

That means the model is bigger than the free memory currently available to Ollama. Close other apps, lower `TopK` to `1` or `2`, or switch to a smaller Ollama model on that computer.

### Page says the index is still loading

Wait a little longer. The server may be up before the index-ready flag flips to ready.
