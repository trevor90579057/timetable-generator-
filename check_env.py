import sys
import shutil

def main():
    print('Checking environment...')
    py = shutil.which('python') or shutil.which('python3')
    if not py:
        print('Python not found in PATH. Install Python 3.8+ from https://www.python.org/downloads/ and select "Add to PATH".')
        return 1
    print('Python:', py)
    print('Version:', sys.version.splitlines()[0])
    pip = shutil.which('pip')
    if not pip:
        print('pip not found. Try: python -m ensurepip --upgrade')
    else:
        print('pip:', pip)
    try:
        import venv  # noqa: F401
        print('venv module: available')
    except Exception:
        print('venv module: not available')
    print('Quick start commands:')
    print('  python -m venv venv')
    print('  .\\venv\\Scripts\\Activate.ps1   (PowerShell)')
    print('  venv\\Scripts\\activate.bat      (CMD)')
    print('  pip install -r requirements.txt')
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
