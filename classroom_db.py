import json
import os
from functools import lru_cache

DB_FILE = 'classrooms_persistent.json'

def load_classrooms_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_classrooms_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

CLASSROOMS_DB = load_classrooms_db()

def add_classroom(code, name, building, capacity, room_type, equipment=None, available_slots=None):
    """Add new classroom."""
    if code in CLASSROOMS_DB:
        return False, "Classroom ID already exists"
    CLASSROOMS_DB[code] = {
        'code': code,
        'name': name,
        'building': building,
        'capacity': capacity,
        'room_type': room_type,
        'equipment': equipment or [],
        'available_slots': available_slots or []
    }
    save_classrooms_db(CLASSROOMS_DB)
    return True, "Classroom added successfully"

@lru_cache(maxsize=32)
def get_classrooms():
    """Get all classrooms."""
    return CLASSROOMS_DB

def update_classroom(code, **kwargs):
    """Update classroom info."""
    if code not in CLASSROOMS_DB:
        return False, "Classroom not found"
    for key, value in kwargs.items():
        CLASSROOMS_DB[code][key] = value
    save_classrooms_db(CLASSROOMS_DB)
    return True, "Classroom updated successfully"

def delete_classroom(code):
    """Delete classroom."""
    if code not in CLASSROOMS_DB:
        return False, "Classroom not found"
    del CLASSROOMS_DB[code]
    save_classrooms_db(CLASSROOMS_DB)
    return True, "Classroom deleted successfully"

