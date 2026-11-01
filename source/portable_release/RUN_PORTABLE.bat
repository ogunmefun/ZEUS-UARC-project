@echo off
setlocal
cd /d "%~dp0"

if not exist "RITA_Portable\RITA_Portable.exe" (
  echo Portable executable not found.
  pause
  exit /b 1
)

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

set "OLLAMA_STARTED=0"

if exist "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" (
  start "" /min "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" serve
  set "OLLAMA_STARTED=1"
)

where ollama >nul 2>nul
if %errorlevel%==0 if "%OLLAMA_STARTED%"=="0" (
  start "" /min ollama serve
)

if not exist "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" (
  where ollama >nul 2>nul
  if errorlevel 1 (
    echo.
    echo Ollama was not found on this computer.
    echo Install Ollama and make sure the model %PIPELINE_OLLAMA_MODEL% is available.
    echo Example:
    echo   ollama pull %PIPELINE_OLLAMA_MODEL%
    echo.
    pause
    exit /b 1
  )
)

echo Starting RITA Portable...
start "RITA Portable Server" /D "%~dp0RITA_Portable" "RITA_Portable.exe"

echo Waiting for local server at http://127.0.0.1:8000 ...
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$deadline=(Get-Date).AddSeconds(90); $ready=$false; while((Get-Date) -lt $deadline){ try { $resp=Invoke-WebRequest -Uri 'http://127.0.0.1:8000/health' -UseBasicParsing -TimeoutSec 5; if($resp.StatusCode -eq 200){ $ready=$true; break } } catch {}; Start-Sleep -Seconds 3 }; if(-not $ready){ exit 1 }"

if errorlevel 1 (
  echo The server did not become ready in time.
  echo You can still wait a bit longer, then open http://127.0.0.1:8000 manually.
  pause
  exit /b 1
)

start "" "http://127.0.0.1:8000"
echo Browser opened. If queries say the index is still initializing, wait a little longer and try again.

endlocal
