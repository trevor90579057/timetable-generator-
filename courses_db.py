import json
import os
from functools import lru_cache

DB_FILE = 'courses_persistent.json'

def load_courses_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_courses_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

COURSES_DB = load_courses_db()

def add_course(code, name, department, semester, credits, instructor, sessions_per_week, classroom_type, prerequisites=None):
    """Add new course."""
    if code in COURSES_DB:
        return False, "Course code already exists"
    COURSES_DB[code] = {
        'code': code,
        'name': name,
        'department': department,
        'semester': semester,
        'credits': credits,
        'instructor': instructor,
        'sessions_per_week': sessions_per_week,
        'classroom_type': classroom_type,
        'prerequisites': prerequisites or []
    }
    save_courses_db(COURSES_DB)
    return True, "Course added successfully"

@lru_cache(maxsize=32)
def get_courses():
    """Get all courses (persistent)."""
    return COURSES_DB

def update_course(code, **kwargs):
    """Update course info."""
    if code not in COURSES_DB:
        return False, "Course not found"
    for key, value in kwargs.items():
        COURSES_DB[code][key] = value
    save_courses_db(COURSES_DB)
    return True, "Course updated successfully"

def delete_course(code):
    """Delete course."""
    if code not in COURSES_DB:
        return False, "Course not found"
    del COURSES_DB[code]
    save_courses_db(COURSES_DB)
    return True, "Course deleted successfully"

