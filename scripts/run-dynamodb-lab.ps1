$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot
Write-Host "=== GrainGate DynamoDB practical ===" -ForegroundColor Cyan

$health = Invoke-WebRequest -Uri "http://localhost:4566/_floci/health" -UseBasicParsing -TimeoutSec 5
if ($health.StatusCode -ne 200) { throw "Floci health check failed. No resources were changed." }

python -c "import boto3" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing boto3..." -ForegroundColor Yellow
    python -m pip install --user boto3
    if ($LASTEXITCODE -ne 0) { throw "boto3 installation failed." }
}

Write-Host "Running DynamoDB create/write/read exercise..." -ForegroundColor Cyan
python ".\scripts\dynamodb_lab.py"
if ($LASTEXITCODE -ne 0) { throw "DynamoDB lab failed. See the error above." }
Write-Host "DynamoDB practical completed." -ForegroundColor Green
