@echo off
REM run.bat - create venv if missing, activate, install deps, run app
cd /d %~dp0
where python >nul 2>&1
if errorlevel 1 (
    echo Python not found. Please install Python 3.8+ and add it to PATH:
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

if not exist venv (
    python -m venv venv
)

call venv\Scripts\activate.bat
pip install -r requirements.txt
REM Run on port 8080 to avoid local port conflicts
python -c "from app import app; app.run(host='0.0.0.0', port=8080, debug=True)"
