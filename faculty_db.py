import json
import os
from functools import lru_cache

DB_FILE = 'faculty_persistent.json'

def load_faculty_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_faculty_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

FACULTY_DB = load_faculty_db()

def add_faculty(code, name, department, expertise, max_hours=16, preferred_slots=None, unavailable_slots=None):
    """Add new faculty member."""
    if code in FACULTY_DB:
        return False, "Faculty ID already exists"
    FACULTY_DB[code] = {
        'code': code,
        'name': name,
        'department': department,
        'expertise': expertise or [],
        'max_hours_per_week': max_hours,
        'preferred_slots': preferred_slots or [],
        'unavailable_slots': unavailable_slots or [],
        'assigned_courses': []
    }
    save_faculty_db(FACULTY_DB)
    return True, "Faculty added successfully"

@lru_cache(maxsize=32)
def get_faculty():
    """Get all faculty."""
    return FACULTY_DB

def update_faculty(code, **kwargs):
    """Update faculty info."""
    if code not in FACULTY_DB:
        return False, "Faculty not found"
    for key, value in kwargs.items():
        FACULTY_DB[code][key] = value
    save_faculty_db(FACULTY_DB)
    return True, "Faculty updated successfully"

def delete_faculty(code):
    """Delete faculty."""
    if code not in FACULTY_DB:
        return False, "Faculty not found"
    del FACULTY_DB[code]
    save_faculty_db(FACULTY_DB)
    return True, "Faculty deleted successfully"

def get_faculty_courses(code):
    """Get faculty assigned courses."""
    faculty = FACULTY_DB.get(code, {})
    return faculty.get('assigned_courses', [])

