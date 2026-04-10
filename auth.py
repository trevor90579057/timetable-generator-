from werkzeug.security import generate_password_hash, check_password_hash

# In-memory user database (in production, use a real database like SQLite/PostgreSQL)
USERS = {
    'admin': {
        'password_hash': generate_password_hash('admin123'),
        'role': 'admin',
        'name': 'Dr. Rajesh Kumar',
        'department': 'Administration',
        'email': 'admin@patta.edu'
    },
    'registrar': {
        'password_hash': generate_password_hash('registrar123'),
        'role': 'registrar',
        'name': 'Ms. Priya Sharma',
        'department': 'Registrar Office',
        'email': 'registrar@patta.edu'
    },
    'faculty1': {
        'password_hash': generate_password_hash('faculty123'),
        'role': 'faculty',
        'name': 'Prof. Arun Singh',
        'department': 'Computer Science',
        'email': 'arun.singh@patta.edu'
    },
    # convenience alias matching documentation/demo username
    'faculty_mr_a': {
        'password_hash': generate_password_hash('faculty123'),
        'role': 'faculty',
        'name': 'Prof. Arun Singh',
        'department': 'Computer Science',
        'email': 'arun.singh@patta.edu'
    },
    'student_cs001': {
        'password_hash': generate_password_hash('student123'),
        'role': 'student',
        'name': 'Amit Patel',
        'program': 'CS',
        'semester': 2,
        'email': 'cs001@patta.edu'
    },
    'student_cs002': {
        'password_hash': generate_password_hash('student123'),
        'role': 'student',
        'name': 'Pooja Verma',
        'program': 'CS',
        'semester': 2,
        'email': 'cs002@patta.edu'
    },
    'student_ec001': {
        'password_hash': generate_password_hash('student123'),
        'role': 'student',
        'name': 'Rahul Singh',
        'program': 'EC',
        'semester': 3,
        'email': 'ec001@patta.edu'
    }
}

def register_user(username, password, name, role='student'):
    """Register a new user."""
    if username in USERS:
        return False, "User already exists"
    USERS[username] = {
        'password_hash': generate_password_hash(password),
        'role': role,
        'name': name
    }
    return True, "User registered successfully"

def authenticate_user(username, password):
    """Authenticate user with password."""
    if username not in USERS:
        return False, None
    if check_password_hash(USERS[username]['password_hash'], password):
        return True, USERS[username]
    return False, None

def get_user(username):
    """Get user info by username."""
    return USERS.get(username)

def is_admin(username):
    """Check if user is admin."""
    user = USERS.get(username)
    return user and user.get('role') == 'admin'

def is_student(username):
    """Check if user is student."""
    user = USERS.get(username)
    return user and user.get('role') == 'student'
def add_student(username, password, name, email, program='CS', semester=1):
    """Add a new student user (admin only)."""
    if username in USERS:
        return False, "Username already exists"
    if not username or not password or not name or not email:
        return False, "All fields are required"
    if len(password) < 5:
        return False, "Password must be at least 5 characters"
    
    USERS[username] = {
        'password_hash': generate_password_hash(password),
        'role': 'student',
        'name': name,
        'email': email,
        'program': program,
        'semester': semester
    }
    return True, f"Student {name} added successfully"

def get_all_students():
    """Get all student users."""
    return {k: v for k, v in USERS.items() if v.get('role') == 'student'}

def get_student(username):
    """Get specific student by username."""
    user = USERS.get(username)
    if user and user.get('role') == 'student':
        return user
    return None

def delete_student(username):
    """Delete a student user (admin only)."""
    if username not in USERS:
        return False, "User not found"
    user = USERS[username]
    if user.get('role') != 'student':
        return False, "Can only delete student accounts"
    del USERS[username]
    return True, f"Student {username} deleted successfully"

def update_student(username, name=None, email=None, program=None, semester=None):
    """Update student information."""
    if username not in USERS:
        return False, "User not found"
    user = USERS[username]
    if user.get('role') != 'student':
        return False, "Can only update student accounts"
    
    if name:
        user['name'] = name
    if email:
        user['email'] = email
    if program:
        user['program'] = program
    if semester is not None:
        user['semester'] = semester
    
    return True, f"Student {username} updated successfully"


import secrets
import time
from werkzeug.security import generate_password_hash

RESET_TOKENS = {}  # username: {'token': str, 'expires': float}

def initiate_password_reset(username):
    """Initiate password reset for user."""
    if username not in USERS:
        return False, "User not found"
    user = USERS[username]
    email = user.get('email')
    if not email:
        return False, "No email associated with this user"
    
    # Generate token
    token = secrets.token_urlsafe(32)
    RESET_TOKENS[username] = {
        'token': token,
        'expires': time.time() + 3600  # 1 hour
    }
    
    # Demo: Simulate sending email
    print(f"[DEMO EMAIL] To: {email}")
    print(f"[DEMO EMAIL] Subject: Password Reset - Patta Technical College")
    print(f"[DEMO EMAIL] Body: Click to reset: http://localhost:8080/reset_password/{token}")
    print(f"[DEMO EMAIL] Expires in 1 hour")
    
    return True, "Reset link sent to your email (check console for demo)"

def find_user_by_email(email):
    """Find user by email."""
    for username, user in USERS.items():
        if user.get('email') == email:
            return username
    return None

def complete_password_reset(token, new_password):
    """Complete password reset."""
    for username, data in list(RESET_TOKENS.items()):
        if data['token'] == token and data['expires'] > time.time():
            USERS[username]['password_hash'] = generate_password_hash(new_password)
            del RESET_TOKENS[username]
            return True, "Password reset successfully"
    return False, "Invalid or expired token"


def change_password(username, current_password, new_password):
    """Change password after verifying current one."""
    if username not in USERS:
        return False, "User not found"
    if not check_password_hash(USERS[username]['password_hash'], current_password):
        return False, "Current password incorrect"
    USERS[username]['password_hash'] = generate_password_hash(new_password)
    return True, "Password changed successfully"


def update_profile(username, **kwargs):
    """Update user profile fields (name, email, etc.)."""
    if username not in USERS:
        return False, "User not found"
    user = USERS[username]
    updated = False
    for key, value in kwargs.items():
        if key in user and value != user[key]:
            user[key] = value
            updated = True
    return updated, "Profile updated successfully" if updated else "No changes made"


