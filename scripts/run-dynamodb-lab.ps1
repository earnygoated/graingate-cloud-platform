$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot
Write-Host "=== GrainGate DynamoDB practical ===" -ForegroundColor Cyan

try {
    $health = Invoke-WebRequest -Uri "http://localhost:4566/_floci/health" -UseBasicParsing -TimeoutSec 5
    if ($health.StatusCode -ne 200) { throw "Floci health check failed. No resources were changed." }
}
catch {
    throw "Cannot reach Floci at localhost:4566. Check that the existing Floci backend is running. Details: $($_.Exception.Message)"
}

# Use find_spec so a missing boto3 package returns a clean exit code rather than a traceback.
python -c "import importlib.util,sys; sys.exit(0 if importlib.util.find_spec('boto3') else 1)"
$boto3Check = $LASTEXITCODE
if ($boto3Check -ne 0) {
    Write-Host "Installing boto3..." -ForegroundColor Yellow
    python -m pip install --user boto3
    if ($LASTEXITCODE -ne 0) { throw "boto3 installation failed. No DynamoDB table was created." }
}

Write-Host "Running DynamoDB create/write/read exercise..." -ForegroundColor Cyan
python ".\scripts\dynamodb_lab.py"
if ($LASTEXITCODE -ne 0) { throw "DynamoDB lab failed. See the error above." }
Write-Host "DynamoDB practical completed." -ForegroundColor Green
