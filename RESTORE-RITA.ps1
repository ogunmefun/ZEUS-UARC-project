param([string]$Destination = (Join-Path $PWD 'restored-rita'))
$ErrorActionPreference='Stop'
$base=$PSScriptRoot
$hashList=Get-Content -LiteralPath (Join-Path $base 'PARTS-SHA256.txt')
$parts=@()
foreach($line in $hashList) {
 if($line -notmatch '^([a-f0-9]{64})  (RITA-complete\.zip\.part\d+)$') {throw 'Invalid checksum line'}
 $expected=$matches[1]; $part=Join-Path $base $matches[2]
 if((Get-FileHash -LiteralPath $part -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) {throw "Checksum failed: $part"}
 $parts+=$part
}
$zip=Join-Path $base 'RITA-restored.zip'
if(Test-Path -LiteralPath $zip) {throw "Already exists: $zip"}
if(Test-Path -LiteralPath $Destination) {throw "Choose a new destination: $Destination"}
$out=[IO.File]::Open($zip,[IO.FileMode]::CreateNew)
try {foreach($part in $parts) {$inputStream=[IO.File]::OpenRead($part);try {$inputStream.CopyTo($out)} finally {$inputStream.Dispose()}}} finally {$out.Dispose()}
Expand-Archive -LiteralPath $zip -DestinationPath $Destination
Write-Output "Restored to $Destination. File checksums are in FILES-SHA256.txt."
