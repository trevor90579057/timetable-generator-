# run.ps1 - create venv, install deps, run app
Set-Location -Path (Split-Path -Path $MyInvocation.MyCommand.Path -Parent)
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    Write-Host "Python was not found. Install Python 3.8+ and check 'Add Python to PATH' during setup." -ForegroundColor Yellow
    Write-Host "Download: https://www.python.org/downloads/" -ForegroundColor Cyan
    exit 1
}
if (-Not (Test-Path .\venv)) {
    python -m venv venv
}
try {
    . .\venv\Scripts\Activate.ps1
} catch {
    Write-Host "If activation fails, run PowerShell as Admin and allow script execution:" -ForegroundColor Yellow
    Write-Host "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser"
}
pip install -r requirements.txt
# Run on port 8080 to avoid local port conflicts
python -c "from app import app; app.run(host='0.0.0.0', port=8080, debug=True)"
