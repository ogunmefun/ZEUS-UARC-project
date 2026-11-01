param(
    [string]$Name = "RITA_Portable"
)

$ErrorActionPreference = "Stop"
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path | Split-Path -Parent
$releaseRoot = Join-Path $projectRoot "portable_release"
$buildRoot = Join-Path $releaseRoot "build"
$packageRoot = Join-Path $releaseRoot "RITA_Sendable_Package"
$specPath = Join-Path $releaseRoot ($Name + ".spec")
$startHere = Join-Path $releaseRoot "START_HERE.txt"
$venvPython = Join-Path $projectRoot ".venv\Scripts\python.exe"
$pythonExe = if (Test-Path $venvPython) { $venvPython } else { "python" }

if (Test-Path (Join-Path $releaseRoot $Name)) {
    Remove-Item -Recurse -Force (Join-Path $releaseRoot $Name)
}

if (Test-Path $buildRoot) {
    Remove-Item -Recurse -Force $buildRoot
}

if (Test-Path $specPath) {
    Remove-Item -Force $specPath
}

if (Test-Path $packageRoot) {
    Remove-Item -Recurse -Force $packageRoot
}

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

New-Item -ItemType Directory -Path $packageRoot | Out-Null
Copy-Item -Recurse -Force (Join-Path $releaseRoot $Name) (Join-Path $packageRoot $Name)
Copy-Item -Force (Join-Path $releaseRoot "RUN_PORTABLE.bat") $packageRoot
Copy-Item -Force (Join-Path $releaseRoot "PORTABLE_USER_MANUAL.md") $packageRoot
Copy-Item -Force $startHere $packageRoot
