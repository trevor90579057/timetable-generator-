import json
import os
from datetime import datetime

DB_FILE = 'student_enrollments.json'

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

def get_student_enrollments(username):
    db = load_db()
    return db.get(username, [])

def add_enrollment(username, course_code, semester):
    db = load_db()
    if username not in db:
        db[username] = []
    enrollment = {
        'course_code': course_code,
        'semester': semester,
        'enrolled_date': datetime.now().isoformat()
    }
    db[username].append(enrollment)
    save_db(db)
    return True, 'Enrollment added'

def get_all_enrollments():
    return load_db()

# Sample data
if not os.path.exists(DB_FILE):
    sample_db = {
        'student_cs001': [
            {'course_code': 'CS101', 'semester': 1},
            {'course_code': 'CS102', 'semester': 1},
            {'course_code': 'MATH101', 'semester': 1}
        ],
        'student_cs002': [
            {'course_code': 'CS101', 'semester': 1},
            {'course_code': 'PHYS101', 'semester': 1}
        ]
    }
    save_db(sample_db)
