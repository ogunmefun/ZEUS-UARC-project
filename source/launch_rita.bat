@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
  echo Creating virtual environment...
  python -m venv .venv
)

call ".venv\Scripts\activate.bat"

echo Installing or updating dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if "%RITA_DATA_DIR%"=="" (
  set "RITA_DATA_DIR=%USERPROFILE%\Documents\index_storage\extracted"
)

if "%RITA_PERSIST_DIR%"=="" (
  set "RITA_PERSIST_DIR=%USERPROFILE%\Documents\index_storage\_indices\extracted"
)

if "%PIPELINE_LLM%"=="" (
  set "PIPELINE_LLM=ollama"
)

if "%PIPELINE_OLLAMA_MODEL%"=="" (
  set "PIPELINE_OLLAMA_MODEL=llama3.2:3b"
)

if exist "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" (
  start "" /min "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" serve
)

echo.
echo RITA_DATA_DIR=%RITA_DATA_DIR%
echo RITA_PERSIST_DIR=%RITA_PERSIST_DIR%
echo PIPELINE_LLM=%PIPELINE_LLM%
echo PIPELINE_OLLAMA_MODEL=%PIPELINE_OLLAMA_MODEL%
echo.
echo Starting local server on http://127.0.0.1:8000
python api.py

endlocal
