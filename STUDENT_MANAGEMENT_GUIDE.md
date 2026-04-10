# Student Management System - User Guide

## Overview

Admins can now add, edit, and delete multiple students with unique login credentials. Each student gets a personalized account to access their timetable.

---

## Features

### 1. **View All Students**
- Access: `http://localhost:8080/admin/students`
- Shows all registered students in a table
- Quick stats: Total number of students
- Actions: Edit or Delete each student

### 2. **Add New Student**
- Access: `http://localhost:8080/admin/students/add`
- Admin fills in student details:
  - **Username**: Unique login ID (e.g., `john_cs001`)
  - **Password**: Minimum 5 characters
  - **Full Name**: Student's complete name
  - **Email**: Student email address
  - **Program**: CS, EC, ME, CE, or IT
  - **Semester**: 1-8
- Confirmation message shows credentials after successful creation

### 3. **Edit Student Information**
- Access: Via "Edit" button on student list
- Update: Name, email, program, semester
- Cannot change: Username or password
- Immediate changes reflected in system

### 4. **Delete Student**
- Access: Via "Delete" button on student list
- Confirmation required before deletion
- Removes student account permanently
- Cannot be undone (use with caution)

---

## How to Access Student Management

### Step 1: Login as Admin
```
URL: http://localhost:8080/login
Username: admin
Password: admin123
```

### Step 2: Navigate to Admin Dashboard
- Click "Dashboard" or go to `http://localhost:8080/admin`
- You'll see a navigation menu at the top

### Step 3: Click "Manage Students"
- Option 1: Click the "Manage Students" button in navigation
- Option 2: Go directly to `http://localhost:8080/admin/students`

---

## Step-by-Step: Adding a Student

### Method 1: Using Web Interface
1. Go to `/admin/students/add`
2. Fill in the form:
   ```
   Username:  amit_cs001
   Password:  securepass123
   Name:      Amit Patel
   Email:     amit@patta.edu
   Program:   CS
   Semester:  2
   ```
3. Click "Add Student"
4. See confirmation with login credentials
5. Share credentials with student

### Method 2: Programmatic (Python)
```python
from auth import add_student

success, message = add_student(
    username='amit_cs001',
    password='securepass123',
    name='Amit Patel',
    email='amit@patta.edu',
    program='CS',
    semester=2
)

if success:
    print(message)  # "Student Amit Patel added successfully"
```

---

## Student Access

### Students Can:
- Login with their username and password
- View their personalized timetable
- See scheduled courses
- Access timetable schedules

### Login Flow:
1. Go to `http://localhost:8080/login`
2. Enter username and password
3. Get redirected to Student Dashboard
4. View assigned timetable

### Example Student Credentials:
```
Username: student_cs001
Password: student123

OR newly created:
Username: amit_cs001
Password: securepass123
```

---

## API Functions Available

### In `auth.py`:

#### Add Student
```python
add_student(username, password, name, email, program='CS', semester=1)
# Returns: (success: bool, message: str)
```

#### Get All Students
```python
get_all_students()
# Returns: {username: student_info_dict, ...}
```

#### Get Specific Student
```python
get_student(username)
# Returns: student_info_dict or None
```

#### Delete Student
```python
delete_student(username)
# Returns: (success: bool, message: str)
```

#### Update Student
```python
update_student(username, name=None, email=None, program=None, semester=None)
# Returns: (success: bool, message: str)
```

---

## Data Structure

### Student Object Format:
```python
{
    'password_hash': 'hashed_password',    # Encrypted
    'role': 'student',
    'name': 'Amit Patel',
    'email': 'amit@patta.edu',
    'program': 'CS',
    'semester': 2
}
```

### Available Programs:
- **CS**: Computer Science
- **EC**: Electronics & Communication
- **ME**: Mechanical Engineering
- **CE**: Civil Engineering
- **IT**: Information Technology

### Semester Range: 1-8

---

## Validation Rules

All fields are **required**:
- [x] Username must be unique
- [x] Password must be at least 5 characters
- [x] Name must not be empty
- [x] Email must be valid format
- [x] Program must be one of: CS, EC, ME, CE, IT
- [x] Semester must be 1-8

---

## Security Features

1. **Password Hashing**: Passwords are hashed using Werkzeug security
2. **Unique Usernames**: System prevents duplicate usernames
3. **Authentication**: Passwords must match for login
4. **Role-Based Access**: Only admins can manage students
5. **Session Management**: Sessions expire on logout

---

## Bulk Student Import

### Future Enhancement: CSV Import
Currently, students can be added via web form. To add many students at once:

**Workaround (using Python)**:
```python
import csv
from auth import add_student

with open('new_students.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        success, msg = add_student(
            username=row['username'],
            password=row['password'],
            name=row['name'],
            email=row['email'],
            program=row['program'],
            semester=int(row['semester'])
        )
        print(f"{row['name']}: {msg}")
```

**CSV Format** (`new_students.csv`):
```csv
username,password,name,email,program,semester
john_cs001,pass123,John Doe,john@patta.edu,CS,2
jane_cs002,pass456,Jane Smith,jane@patta.edu,CS,2
bob_ec001,pass789,Bob Wilson,bob@patta.edu,EC,3
```

---

## Troubleshooting

### Issue: "Username already exists"
- **Solution**: Choose a different username or delete existing user first

### Issue: "Password must be at least 5 characters"
- **Solution**: Enter a password with minimum 5 characters

### Issue: Student cannot login
- **Possible causes**:
  - Typo in username or password
  - Account was deleted
  - Session expired (refresh page)
- **Solution**: Check username/password on students list

### Issue: Cannot access student management
- **Possible cause**: Not logged in as admin
- **Solution**: Login as admin (username: `admin`, password: `admin123`)

---

## Admin Dashboard Navigation

After logging in as admin, you'll see these buttons:
- **Dashboard** - Main admin page with timetable generation
- **Manage Students** - View, add, edit, delete students
- **Analytics** - View system analytics
- **Objectives** - View system objectives compliance

---

## Current Student Base

### Pre-loaded Students:
1. **student_cs001** - Amit Patel (CS, Sem 2)
2. **student_cs002** - Pooja Verma (CS, Sem 2)
3. **student_ec001** - Rahul Singh (EC, Sem 3)

### Add More Students:
- Use the "Manage Students" interface
- Students get instant login access
- No server restart needed

---

## Best Practices

1. **Username Convention**: Use format like `firstname_program###`
   - Good: `amit_cs001`, `jane_ec002`
   - Bad: `student1`, `user123`

2. **Password Policy**:
   - Use strong passwords (8+ chars for production)
   - Include mix of letters and numbers
   - Don't reuse across systems

3. **Email Format**: Use institutional emails
   - Format: `name@patta.edu`
   - Helps with identification

4. **Document Changes**: Keep record of new accounts created

5. **Regular Backups**: Current system uses in-memory storage
   - Data is lost on server restart
   - For production: use database

---

## Advanced: Database Integration (Future)

To add persistent storage, replace in-memory `USERS` with:
- SQLite
- PostgreSQL
- MySQL

This would allow:
- Persistent student records
- Audit logs
- Backup/restore capability
- Multi-server deployment

---

## Summary

| Feature | Status | Access |
|---------|--------|--------|
| Add Students | [✓] Ready | `/admin/students/add` |
| View Students | [✓] Ready | `/admin/students` |
| Edit Students | [✓] Ready | Click "Edit" button |
| Delete Students | [✓] Ready | Click "Delete" button |
| Student Login | [✓] Ready | `/login` with credentials |
| Unique Credentials | [✓] Ready | Each student has unique account |
| Duplicate Prevention | [✓] Ready | Cannot create duplicate usernames |

---

**System ready for multi-student enrollment!**

Last Updated: February 11, 2026
