# RITA Portable User Manual

This is the lighter portable package for Windows.

It includes the app and runtime, but it does not include your document corpus or saved index. The person receiving it must already have access to the documents they want to analyze.

## What The User Needs

- Windows 10 or Windows 11
- Ollama installed
- The Ollama model `llama3.2:3b` downloaded locally
- About 12 GB free disk space recommended
- About 16 GB RAM recommended for smoother answers
- About 4 GB of free available memory at query time for `llama3.2:3b`
- A documents folder and, ideally, a saved index folder

They do not need:

- Python
- the source code
- VS Code

## Default Folder Locations

If the user does nothing, RITA looks for:

- `C:\Users\<username>\Documents\index_storage\extracted`
- `C:\Users\<username>\Documents\index_storage\_indices\extracted`

That means:

- put source documents in the `extracted` folder
- put the saved index in the `_indices\extracted` folder

If those folders do not exist, the user can point RITA somewhere else by setting:

- `RITA_DATA_DIR`
- `RITA_PERSIST_DIR`

## First-Time Setup

1. Extract the zip file completely.
2. Install Ollama if it is not already installed.
3. Open a terminal and run:
   `ollama pull llama3.2:3b`
4. Make sure the document folder exists.
5. If available, copy the saved index into the index folder too.

## How To Run

1. Open the extracted package folder.
2. Double-click `RUN_PORTABLE.bat`.
3. Wait for the local server to start.
4. The browser should open automatically to `http://127.0.0.1:8000`.
5. If the page says the index is still loading, wait and try again.
6. For the best chance of a direct Ollama answer, keep `TopK` between `1` and `2`.

## Expected Startup Time

- If the saved index already exists: usually about 30 to 90 seconds
- If the app has to build a new index: it can take several minutes or much longer for a large corpus

## Recommended System Space

For a comfortable setup, recommend:

- at least 12 GB free for the lighter package
- more free space if the user will build a new index
- extra space for Ollama models, which can be several GB on their own

## Troubleshooting

### `No module named 'llama_index.llms.ollama'`

The package was built incorrectly or an older package copy is being used. Replace it with the latest rebuilt zip.

### `127.0.0.1 refused to connect`

The server is still starting or exited early. Start `RUN_PORTABLE.bat` again and wait longer.

### The page opens but says `Index not ready`

The API is online, but the index is still loading or building. Wait a little longer, then rerun the question.

### Answers are slow

Ollama is doing real local generation now, so broad prompts can be slower than the old mock setup. Use narrower prompts or smaller `TopK` values for faster results.

### Ollama says there is not enough memory

If Ollama reports a memory error, close other apps, lower `TopK` to `1` or `2`, or switch to an even smaller Ollama model on that computer.

### The user wants zero setup

Use the full package instead. It includes the document copy and saved index.
