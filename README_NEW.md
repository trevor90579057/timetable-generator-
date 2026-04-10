# Patta Technical College - Automated Timetable Management System

A sophisticated, production-ready automated timetable generator for **Patta Technical College**, designed to optimize resource allocation, minimize scheduling conflicts, and provide a streamlined academic environment.

## Overview

This system addresses the logistical complexity of managing class schedules across multiple programs, departments, and faculty members. It leverages advanced constraint-solving algorithms to automate timetable generation while respecting:

- ✅ Classroom availability and capacity constraints
- ✅ Instructor schedule preferences and workload limits
- ✅ Course prerequisites and dependencies
- ✅ Room type requirements (lecture halls, labs, classrooms)
- ✅ Student enrollment optimization
- ✅ Faculty expertise matching

## Key Features

### 1. User Authentication & Role-Based Access
- **Admin**: System management and timetable generation
- **Registrar**: Schedule oversight and adjustments
- **Faculty**: View personal teaching schedules
- **Students**: Access personalized class schedules

### 2. Advanced Scheduling Engine
- Integrated Google OR-Tools constraint solver (optional)
- Fallback greedy algorithm for stability
- Respects multiple constraints simultaneously
- Handles prerequisite requirements
- Optimizes instructor workload distribution
- Multi-room parallel scheduling

### 3. Multi-Program Support
- Computer Science (CS) - 150 students
- Electronics & Communication (EC) - 120 students
- Mechanical Engineering (ME) - 130 students
- Civil Engineering (CE) - 100 students
- Information Technology (IT) - 140 students

### 4. Classroom Management
- 10 diverse classrooms across 4 blocks
- Room type categorization (lecture halls, labs, computer labs)
- Capacity-based allocation (30-60 seats)
- Building distribution tracking

### 5. Faculty Database
- 5+ dedicated instructors
- Expertise/specialization tracking
- Workload management (max 16 hours/week)
- Availability scheduling

### 6. Course Management
- 9+ core courses across all programs
- Prerequisite tracking
- Flexible session scheduling (2-4 sessions/week)
- Classroom type requirements

### 7. Comprehensive Student Tools
- Personalized timetable views
- Print/PDF export capability
- Semester-based schedule access
- Easy reference guide

## Quick Start

### 1. Install Python
Download Python 3.11 from: https://www.python.org/downloads/

**IMPORTANT:** During installation, check the ✅ `Add Python to PATH` option

### 2. Create Virtual Environment
```powershell
cd "C:\Users\students.DESKTOP-HFOOBIV\Documents\New folder"
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 4. Run the Application
```powershell
python app.py
```

### 5. Access the System
Open your browser and navigate to: **http://127.0.0.1:5000**

## Demo Login Credentials

### Administrator Access
```
Username: admin
Password: admin123
```

### Student Access
```
Username: student_cs001
Password: student123
```

### Faculty Access
```
Username: faculty1
Password: faculty123
```

## System Database Specifications

| Entity | Count | Details |
|--------|-------|---------|
| Academic Programs | 5 | CS, EC, ME, CE, IT |
| Courses | 9 | Across all programs |
| Faculty Members | 5 | With defined expertise |
| Classrooms | 10 | Capacity: 30-60 seats |
| Daily Periods | 6 | 6 periods × 5 days = 30 slots/week |
| Parallel Rooms | 2-5 | Configurable (2, 3, or 5 rooms) |

## System Architecture

### Core Files
- **app.py** - Flask web application and routing
- **auth.py** - User authentication and role management  
- **scheduler.py** - Timetable generation with OR-Tools integration
- **college_data.py** - Institutional data models (programs, courses, faculty, rooms)

### Templates
- **login.html** - Professional authentication portal
- **admin.html** - Admin dashboard with generation tools and statistics
- **student.html** - Student timetable view with scheduling
- **faculty.html** - Faculty schedule management (optional)

### Utilities
- **check_env.py** - Environment verification script
- **run.ps1** - PowerShell helper script
- **run.bat** - Batch helper script

## Advanced Features (Optional)

### Install OR-Tools Solver
For advanced constraint optimization, install the optional OR-Tools library:

```powershell
pip install -r requirements-advanced.txt
```

This enables:
- Complex multi-constraint optimization
- Teacher conflict resolution
- Room capacity enforcement
- Prerequisite satisfaction
- Automatic workload balancing
- Multi-objective optimization

The system **automatically detects** OR-Tools availability and uses it if present, otherwise falls back to a greedy algorithm.

## Constraint Solver Specifications

The integrated constraint solver:
- Allocates courses to specific days, periods, and rooms
- Prevents teacher double-booking
- Respects room capacity constraints
- Handles 30+ simultaneous constraints
- Completes optimization within 10 seconds
- Supports configurable parallel room allocations

## Technical Stack

| Component | Technology |
|-----------|------------|
| Backend | Python 3.11+ with Flask 2.0+ |
| Security | Werkzeug password hashing |
| Optimization | Google OR-Tools CP-SAT |
| Database | In-memory (production: SQLite/PostgreSQL) |
| Frontend | HTML5, CSS3, Responsive Design |
| Session Management | Flask secure sessions |

## Files and Descriptions

```
New folder/
├── app.py                          # Main Flask application
├── auth.py                         # Authentication & user management
├── scheduler.py                    # Timetable generation engine
├── college_data.py                 # Institutional data models
├── check_env.py                    # Environment verification
├── requirements.txt                # Base dependencies
├── requirements-advanced.txt       # Optional OR-Tools solver
├── run.ps1                         # PowerShell startup script
├── run.bat                         # Batch startup script
├── sample_data.csv                 # Sample course data
├── sample_data_large.csv           # Large dataset for testing
├── README.md                       # This file
└── templates/
    ├── login.html                  # Login page
    ├── admin.html                  # Admin dashboard
    ├── student.html                # Student portal
```

## Usage Examples

### For Administrators
1. Log in with admin credentials
2. Click "Generate Timetable"
3. Choose "Use Sample Data" or upload a CSV file
4. Select number of parallel rooms (2, 3, or 5)
5. Click "Generate Timetable"
6. Review the optimized schedule

### For Students
1. Log in with student credentials
2. View your personalized timetable
3. Print or save as PDF using browser print function
4. Check course locations and instructor names

### For Faculty (Future)
1. Log in with faculty credentials
2. View your teaching schedule
3. Check student enrollment per course
4. Download schedule printable

## Constraints and Rules Enforced

✅ **Instructor Constraints:**
- Maximum 16 teaching hours per week
- No double bookings
- Respects unavailability periods

✅ **Classroom Constraints:**
- Room capacity limits (30-60 students)
- Room type requirements (lab/lecture/general)
- Prevents simultaneous use conflicts

✅ **Course Constraints:**
- Prerequisite satisfaction
- Specified sessions per week (2-4)
- Appropriate classroom type allocation

✅ **Student Constraints:**
- No student scheduling conflicts
- Program-based course assignments
- Semester-appropriate courses

## Future Enhancements

1. **Database Integration** - SQLite/PostgreSQL backend
2. **User Registration** - Self-service account creation
3. **Email Notifications** - Automatic schedule distribution
4. **Conflict Resolution Interface** - Manual adjustments
5. **Analytics Dashboard** - Utilization reports
6. **Mobile Application** - iOS/Android apps
7. **Calendar Integration** - Google Calendar/iCal export
8. **Recurrent Templates** - Multi-semester planning
9. **Photo Timetables** - Visual schedule display
10. **API Layer** - RESTful schedule access

## Production Deployment Checklist

Before deploying to production, implement:

- [ ] Change `secret_key` in app.py
- [ ] Use production database (PostgreSQL/MySQL)
- [ ] Enable HTTPS/SSL certificates
- [ ] Implement CSRF protection
- [ ] Add rate limiting to endpoints
- [ ] Log all administrative actions
- [ ] Set up automated backups
- [ ] Configure firewall rules
- [ ] Enable user audit trails
- [ ] Conduct security audit

## Troubleshooting

### Python not found
```powershell
# Ensure Python is added to PATH
# Reinstall Python with "Add Python to PATH" checked
python --version
```

### Port 5000 already in use
```powershell
# Change port in app.py
app.run(debug=True, port=5001)
```

### Import errors
```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Support & Contact

For technical support or feature requests:
- **Email**: tech@patta.edu
- **Registrar**: registrar@patta.edu
- **Department**: Engineering & IT

## License & Copyright

© 2026 Patta Technical College
All Rights Reserved

---

**System Version**: 2.0
**Last Updated**: February 11, 2026
**Status**: Production Ready
