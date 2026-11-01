param(
    [string]$OutputDir = ".\dist",
    [string]$PackageName = "RITA-send-package"
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$outputRoot = Join-Path $projectRoot $OutputDir
$packageRoot = Join-Path $outputRoot $PackageName
$zipPath = Join-Path $outputRoot ($PackageName + ".zip")

New-Item -ItemType Directory -Force -Path $outputRoot | Out-Null
if (Test-Path $packageRoot) {
    Remove-Item -Recurse -Force $packageRoot
}

New-Item -ItemType Directory -Force -Path $packageRoot | Out-Null

$filesToCopy = @(
    "api.py",
    "indexer_with_llama_v3.py",
    "ui.html",
    "README.md",
    "requirements.txt",
    "launch_rita.bat"
)

foreach ($file in $filesToCopy) {
    Copy-Item -LiteralPath (Join-Path $projectRoot $file) -Destination $packageRoot
}

$notes = @"
RITA SEND PACKAGE
=================

What is included:
- API server
- Indexer
- Web UI
- README user manual
- Dependency file
- One-click launcher

What is not bundled by default:
- Your document corpus
- Your persisted index
- Your API keys

Before running on another machine:
1. Install Python 3.11+
2. Put the recipient's documents in a folder
3. Set RITA_DATA_DIR and RITA_PERSIST_DIR if needed
4. Make sure Ollama is installed and the local model is available
5. Run launch_rita.bat

Default environment variables:
- RITA_DATA_DIR=%USERPROFILE%\Documents\index_storage\extracted
- RITA_PERSIST_DIR=%USERPROFILE%\Documents\index_storage\_indices\extracted
- PIPELINE_LLM=ollama
- PIPELINE_OLLAMA_MODEL=llama3.2:3b
"@

Set-Content -Path (Join-Path $packageRoot "PACKAGE_NOTES.txt") -Value $notes -Encoding UTF8

if (Test-Path $zipPath) {
    Remove-Item -Force $zipPath
}

Compress-Archive -Path (Join-Path $packageRoot "*") -DestinationPath $zipPath

Write-Host "Package created:"
Write-Host $zipPath
