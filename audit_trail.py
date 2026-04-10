import json
import os
from datetime import datetime
from auth import get_user

AUDIT_FILE = 'audit_log.json'

def load_audit():
    if os.path.exists(AUDIT_FILE):
        with open(AUDIT_FILE, 'r') as f:
            return json.load(f)
    return []

def log_change(username, action, resource, details=''):
    """Log system changes."""
    entry = {
        'timestamp': datetime.now().isoformat(),
        'user': username,
        'user_role': get_user(username).get('role') if get_user(username) else 'unknown',
        'action': action,
        'resource': resource,
        'details': details
    }
    audits = load_audit()
    audits.append(entry)
    with open(AUDIT_FILE, 'w') as f:
        json.dump(audits, f, indent=2, default=str)
    print(f"[AUDIT] {entry['timestamp']} - {username}: {action} {resource}")

def get_audit_log(limit=50):
    audits = load_audit()[-limit:]
    return audits[::-1]  # Recent first

def backup_databases():
    """Backup all JSON DBs."""
    import shutil
    from glob import glob
    timestamp = datetime.now().strftime('%Y%m%d_%H%M')
    backup_dir = f'backups/timetable_backup_{timestamp}'
    os.makedirs(backup_dir, exist_ok=True)
    
    db_files = glob('*.json') + glob('*_db.py')
    for file in db_files:
        shutil.copy(file, backup_dir)
    log_change('system', 'backup', 'all_databases', backup_dir)
    return f"Backup created: {backup_dir}"

# Validate input helper
import re
def validate_input(field, value, type='string'):
    if type == 'email':
        return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', value) is not None
    if type == 'code':
        return re.match(r'^[A-Z]{2}\d{3}$', value) is not None
    return bool(value.strip())
