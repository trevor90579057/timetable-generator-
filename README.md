Simple Timetable Generator

This is a minimal Flask app that generates a weekly timetable from a CSV of courses.

Quick start (Windows):

1. Create and activate a virtual env:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Install deps and run:

```powershell
pip install -r requirements.txt
python app.py
```

3. Open http://127.0.0.1:5000 in your browser and click "Generate Timetable".

Files:
- `app.py` : Flask application and scheduling logic
- `templates/index.html` : UI
- `sample_data.csv` : example input

Quick-run scripts (Windows)

- `run.ps1` : PowerShell script that creates a virtual env (if missing), activates it, installs dependencies, and starts the app.
- `run.bat` : Command-prompt script that does the same for CMD.

To run the PowerShell helper (from the workspace folder):

```powershell
.\run.ps1
```

Or from CMD use:

```cmd
run.bat
```

Install Python (if missing)

1. Download and install Python 3.8+ from https://www.python.org/downloads/ . During installation on Windows, check "Add Python to PATH".
2. After install, verify in PowerShell or CMD:

```powershell
python --version
pip --version
```

3. You can run a quick environment check script:

```powershell
python check_env.py
```

If `python` or `pip` are not found, rerun the installer and ensure "Add Python to PATH" is selected, or follow the official docs for your OS.

Advanced solver (optional)

If you want a stronger scheduler that respects teacher conflicts and room limits using a constraint solver, install OR-Tools:

```powershell
pip install -r requirements-advanced.txt
```

The app will automatically use OR-Tools if it is available. Use `sample_data_large.csv` to test a more realistic workload.
