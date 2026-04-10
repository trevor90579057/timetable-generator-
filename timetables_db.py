import json
import os
from datetime import datetime
from typing import Dict, List, Optional
from functools import lru_cache

DB_FILE = 'timetables_persistent.json'

def load_timetables_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return []

def save_timetables_db(db: List):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

TIMETABLES_DB = load_timetables_db()

def add_timetable(timetable_data: Dict, semester: int, status: str = 'draft', version: str = '1.0', custom_id: str = None) -> tuple[bool, str]:
    """Add new timetable (readable ID)."""
    if custom_id:
        timetable_id = custom_id
    else:
        timetable_id = f"TT-S{str(semester).zfill(1)}-V{version.replace('.', '_')}-{datetime.now().strftime('%d%b%y')}"
    if any(t['id'] == timetable_id for t in TIMETABLES_DB):
        return False, "ID already exists"
    record = {
        'id': timetable_id,
        'display_id': timetable_id.replace('_', ' ').title(),
        'data': timetable_data,
        'semester': semester,
        'status': status,
        'version': version,
        'created': datetime.now().isoformat(),
        'updated': datetime.now().isoformat()
    }
    TIMETABLES_DB.append(record)
    save_timetables_db(TIMETABLES_DB)
    return True, f"Saved as {timetable_id}"

@lru_cache(maxsize=32)
def get_timetables(status_filter: Optional[str] = None) -> Dict[str, List]:
    """Get timetables, optional filter by status."""
    filtered = [t for t in TIMETABLES_DB if status_filter is None or t['status'] == status_filter]
    return {
        'all': filtered,
        'active': [t for t in filtered if t['status'] == 'active'],
        'drafts': [t for t in filtered if t['status'] == 'draft'],
        'archived': [t for t in filtered if t['status'] == 'archived']
    }

def get_timetable(timetable_id: str) -> Optional[Dict]:
    """Get single timetable."""
    for t in TIMETABLES_DB:
        if t['id'] == timetable_id:
            return t
    return None

def update_timetable(timetable_id: str, updates: Dict) -> tuple[bool, str]:
    """Update (status, version, data)."""
    for t in TIMETABLES_DB:
        if t['id'] == timetable_id:
            t.update(updates)
            t['updated'] = datetime.now().isoformat()
            save_timetables_db(TIMETABLES_DB)
            return True, "Updated successfully"
    return False, "Timetable not found"

def delete_timetable(timetable_id: str) -> tuple[bool, str]:
    """Soft delete (archive)."""
    return update_timetable(timetable_id, {'status': 'archived'})

from notifications import notify_timetable_generated

def publish_timetable(timetable_id: str) -> tuple[bool, str]:
    """Set as active (archive others)."""
    # Archive all active
    for t in TIMETABLES_DB:
        if t['status'] == 'active':
            t['status'] = 'archived'
    
    success, msg = update_timetable(timetable_id, {'status': 'active'})
    if success:
        tt = get_timetable(timetable_id)
        semester = tt.get('semester', 1) if tt else 1
        notify_timetable_generated(timetable_id, semester)
    return success, msg

@lru_cache(maxsize=32)
def get_active_timetable(semester: Optional[int] = None) -> Optional[Dict]:
    """Get current active for semester."""
    for t in TIMETABLES_DB:
        if t['status'] == 'active' and (semester is None or t['semester'] == semester):
            return t
    return None
