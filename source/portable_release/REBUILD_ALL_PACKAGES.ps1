param(
    [string]$Name = "RITA_Portable"
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path | Split-Path -Parent
$releaseRoot = Join-Path $projectRoot "portable_release"
$buildRoot = Join-Path $releaseRoot "build"
$distRoot = Join-Path $releaseRoot $Name
$specPath = Join-Path $releaseRoot ($Name + ".spec")
$sendableRoot = Join-Path $releaseRoot "RITA_Sendable_Package"
$fullRoot = Join-Path $releaseRoot "RITA_Full_Sendable_Package"
$sendableZip = Join-Path $releaseRoot "RITA_Sendable_Package.zip"
$fullZip = Join-Path $releaseRoot "RITA_Full_Sendable_Package.zip"
$sourceDocs = "C:\Users\mideo\Documents\index_storage\extracted"
$sourceIndex = "C:\Users\mideo\Documents\index_storage\_indices\extracted"
$sendableRun = Join-Path $releaseRoot "RUN_PORTABLE.bat"
$sendableManual = Join-Path $releaseRoot "PORTABLE_USER_MANUAL.md"
$sendableStartHere = Join-Path $releaseRoot "START_HERE.txt"
$fullRun = Join-Path $releaseRoot "FULL_RUN_PORTABLE.bat"
$fullManual = Join-Path $releaseRoot "FULL_PORTABLE_USER_MANUAL.md"
$fullStartHere = Join-Path $releaseRoot "FULL_START_HERE.txt"
$fullWarning = Join-Path $releaseRoot "DO_NOT_EDIT_WARNING.txt"
$venvPython = Join-Path $projectRoot ".venv\Scripts\python.exe"
$pythonExe = if (Test-Path $venvPython) { $venvPython } else { "python" }

function Remove-TreeIfExists([string]$path) {
    if (Test-Path $path) {
        Remove-Item -LiteralPath $path -Recurse -Force
    }
}

function Copy-FolderContents([string]$source, [string]$destination) {
    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    Copy-Item -Path (Join-Path $source "*") -Destination $destination -Recurse -Force
}

Write-Host "Stopping old portable processes..."
Get-Process | Where-Object {
    $_.ProcessName -like "RITA_Portable*" -or
    ($_.Path -like "*RITA_Portable*")
} | Stop-Process -Force -ErrorAction SilentlyContinue

Write-Host "Compiling source files..."
& $pythonExe -m py_compile (Join-Path $projectRoot "api.py") (Join-Path $projectRoot "indexer_with_llama_v3.py")

Write-Host "Cleaning previous dist/build artifacts..."
Remove-TreeIfExists $distRoot
Remove-TreeIfExists $buildRoot
if (Test-Path $specPath) {
    Remove-Item -Force $specPath
}

Write-Host "Building fresh portable executable..."
& $pythonExe -m PyInstaller `
  --noconfirm `
  --clean `
  --onedir `
  --name $Name `
  --distpath $releaseRoot `
  --workpath $buildRoot `
  --specpath $releaseRoot `
  --add-data "$($projectRoot)\ui.html;." `
  --hidden-import encodings `
  --hidden-import llama_index.llms.ollama `
  --collect-submodules llama_index `
  --collect-submodules llama_index.llms.ollama `
  --collect-data llama_index `
  --collect-data sentence_transformers `
  --collect-data transformers `
  --collect-data nltk `
  "$($projectRoot)\api.py"

Write-Host "Refreshing sendable package..."
if (-not (Test-Path $sendableRoot)) {
    New-Item -ItemType Directory -Path $sendableRoot | Out-Null
}
Remove-TreeIfExists (Join-Path $sendableRoot $Name)
Copy-FolderContents $distRoot (Join-Path $sendableRoot $Name)
Copy-Item -Force $sendableRun (Join-Path $sendableRoot "RUN_PORTABLE.bat")
Copy-Item -Force $sendableManual (Join-Path $sendableRoot "PORTABLE_USER_MANUAL.md")
Copy-Item -Force $sendableStartHere (Join-Path $sendableRoot "START_HERE.txt")

Write-Host "Refreshing full-data package..."
if (-not (Test-Path $fullRoot)) {
    New-Item -ItemType Directory -Path $fullRoot | Out-Null
}
Remove-TreeIfExists (Join-Path $fullRoot $Name)
Copy-FolderContents $distRoot (Join-Path $fullRoot $Name)
Copy-Item -Force $fullRun (Join-Path $fullRoot "RUN_PORTABLE.bat")
Copy-Item -Force $fullManual (Join-Path $fullRoot "PORTABLE_USER_MANUAL.md")
Copy-Item -Force $fullStartHere (Join-Path $fullRoot "START_HERE.txt")
Copy-Item -Force $fullWarning (Join-Path $fullRoot "DO_NOT_EDIT_WARNING.txt")

if ((Test-Path $sourceDocs) -and (Test-Path $sourceIndex)) {
    Remove-TreeIfExists (Join-Path $fullRoot "index_storage")
    New-Item -ItemType Directory -Path (Join-Path $fullRoot "index_storage\extracted") -Force | Out-Null
    New-Item -ItemType Directory -Path (Join-Path $fullRoot "index_storage\_indices\extracted") -Force | Out-Null
    Copy-FolderContents $sourceDocs (Join-Path $fullRoot "index_storage\extracted")
    Copy-FolderContents $sourceIndex (Join-Path $fullRoot "index_storage\_indices\extracted")

    $compatVector = Join-Path $fullRoot "index_storage\_indices\extracted\vector_store.json"
    $defaultVector = Join-Path $fullRoot "index_storage\_indices\extracted\default__vector_store.json"
    if ((Test-Path $defaultVector) -and -not (Test-Path $compatVector)) {
        Copy-Item -Force $defaultVector $compatVector
    }

    attrib +R /S /D (Join-Path $fullRoot "index_storage\*") | Out-Null
}

Write-Host "Rebuilding zip archives..."
if (Test-Path $sendableZip) { Remove-Item -Force $sendableZip }
if (Test-Path $fullZip) { Remove-Item -Force $fullZip }

Compress-Archive -Path (Join-Path $sendableRoot "*") -DestinationPath $sendableZip -CompressionLevel Optimal
Compress-Archive -Path (Join-Path $fullRoot "*") -DestinationPath $fullZip -CompressionLevel Optimal

Write-Host ""
Write-Host "Rebuild complete."
Write-Host "Sendable zip: $sendableZip"
Write-Host "Full-data zip: $fullZip"
