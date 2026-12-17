$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

Write-Host "=== GrainGate: delivery registration tests ===" -ForegroundColor Cyan
python --version
if ($LASTEXITCODE -ne 0) { throw "Python is not available on PATH." }

python -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { throw "Tests failed. Review the failure output above." }

Write-Host "All delivery-domain tests passed." -ForegroundColor Green
