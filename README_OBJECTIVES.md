# Automated Timetable Management System - Patta Technical College

## Overview

This is a comprehensive Flask-based **Automated Timetable Generator** designed for Patta Technical College. The system addresses complex academic scheduling challenges by optimizing resource allocation, minimizing conflicts, ensuring fair faculty workload distribution, and enabling multi-stakeholder involvement in the timetabling process.

## Problem Statement

Timetabling and resource allocation within Patta Technical College poses a **complex and multifaceted problem** requiring careful consideration and efficient management. The primary challenges include:
- Efficient utilization of classrooms and facilities
- Equitable distribution of teaching assignments
- Prevention of scheduling conflicts
- Ability to quickly adjust schedules
- Accommodation of diverse needs and preferences

## System Objectives

### Objective 1: Resource Allocation Investigation ✓
**Investigate and analyze current resource allocation** (classrooms, faculty, time-slots)
- Tracks usage of 10 classrooms across 4 blocks
- Monitors 5+ faculty members' teaching assignments
- Analyzes 30 weekly time-slots (6 periods × 5 days)
- Provides utilization reports with recommendations

### Objective 2: Timetabling System Investigation ✓
**Investigate current timetabling system and detect inefficiencies**
- Identifies teacher double-bookings and room conflicts
- Detects scheduling conflicts automatically
- Validates prerequisites and constraints
- Ensures room type appropriateness (labs, lecture halls, etc.)

### Objective 3: Fair Workload Distribution ✓
**Determine fair distribution of workload among faculty**
- Balances teaching hours fairly (max 16 hours/week per faculty)
- Aligns courses with instructor specializations and expertise
- Accommodates faculty preferences (class times, formats)
- Honors instructor availability constraints
- Provides fairness metrics and balance status

### Objective 4: Stakeholder Involvement ✓
**Implement multi-stakeholder involvement in scheduling**
- **Students**: Access personalized timetables, view schedules, print/export
- **Faculty**: View teaching schedules, check expertise matching, track workload
- **Registrar**: Oversee complete process, make adjustments, manage offerings
- **Admin**: Generate optimized schedules, configure constraints, monitor performance

## Quick Start (Windows)

### 1. Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Install dependencies and run:

```powershell
pip install -r requirements.txt
python app.py
```

### 3. Access the system:
Open **http://localhost:5000** in your browser

### Demo Credentials:
- **Admin**: Username: `admin` | Password: `admin123`
- **Student**: Username: `student_cs001` | Password: `student123`
- **Faculty**: Username: `faculty_mr_a` | Password: `faculty123`

## Key Features

### Core Scheduling Engine
- **Dual Algorithm Approach**: Uses Google OR-Tools constraint solver (with fallback to greedy algorithm)
- **Conflict Prevention**: Automatically prevents teacher double-bookings and room conflicts
- **Capacity Management**: Respects classroom capacities and room type constraints
- **CSV Input Support**: Upload custom course data via CSV

### Analytics Dashboard
- **Classroom Utilization**: Track room usage rates and capacity efficiency
- **Faculty Workload Analysis**: Monitor teaching hours and fairness metrics
- **Expertise Matching**: Validate course-instructor alignment
- **Conflict Detection**: Identify and report scheduling issues
- **System Recommendations**: Auto-generated improvement suggestions

### Role-Based Access Control
- **Admin Dashboard**: Generate timetables, configure parameters, view analytics
- **Student Portal**: View personal timetable, print schedules
- **Faculty Views**: Track assignments, monitor workload
- **Registrar Access**: Oversee system, generate reports

## File Structure

```
app.py                      # Flask application, routes, main logic
auth.py                     # User authentication, role management
scheduler.py                # Timetable generation algorithm
analysis.py                 # Analytics and fairness assessment
college_data.py             # Institutional data (programs, courses, faculty, rooms)
templates/
  ├── login.html           # Authentication interface
  ├── admin.html           # Admin dashboard and schedule generator
  ├── student.html         # Student timetable view
  ├── analytics.html       # Comprehensive analytics dashboard
  └── objectives.html      # System objectives compliance report
sample_data.csv             # Example course data
requirements.txt            # Python dependencies (Flask, Werkzeug)
requirements-advanced.txt   # Optional: OR-Tools for advanced solving
```

## Institutional Data

### Programs (5)
- Computer Science (CS) - 150 students
- Electronics & Communication (EC) - 120 students
- Mechanical Engineering (ME) - 130 students
- Civil Engineering (CE) - 100 students
- Information Technology (IT) - 140 students

### Classrooms (10)
- 4 Lecture Halls (capacity 50-60)
- 4 Standard Classrooms (capacity 40-45)
- 1 Computer Lab (capacity 30)
- 1 Engineering Lab (capacity 35)

### Faculty (5+)
- Specialized expertise areas
- Experience tracking
- Preference and availability management
- Workload constraints

### Courses (9)
- Core and elective offerings
- Prerequisite tracking
- Multi-session scheduling (2-4 sessions/week)

## Quick-Run Scripts (Windows)

### PowerShell:
```powershell
.\run.ps1
```

### Command Prompt:
```cmd
run.bat
```

These scripts will:
1. Create a virtual environment (if missing)
2. Activate the environment
3. Install dependencies
4. Start the Flask app on http://localhost:5000

## Installation & Setup

### Install Python (if missing)
1. Download Python 3.8+ from https://www.python.org/downloads/
2. During installation, check **"Add Python to PATH"**
3. Verify installation:
```powershell
python --version
pip --version
```

### Environment Check
```powershell
python check_env.py
```

## Advanced Features (Optional)

### Constraint Solver (OR-Tools)
For stronger scheduling with complex constraints, install the advanced solver:

```powershell
pip install -r requirements-advanced.txt
```

The system automatically uses OR-Tools if available. Otherwise, it falls back to a greedy algorithm.

### Test with Larger Dataset
Use `sample_data_large.csv` to test the system with a more realistic workload.

## Analytics Routes

### 1. Dashboard Analytics
**URL**: `/analytics`
- View comprehensive metrics across all dimensions
- Classroom utilization summary
- Faculty workload distribution
- Course-instructor expertise matching
- Scheduling conflict reports
- Auto-generated recommendations

### 2. Objectives Compliance
**URL**: `/objectives`
- Evidence of meeting all 4 system objectives
- Detailed compliance breakdown
- Stakeholder involvement documentation
- Quantitative metrics by objective

### 3. JSON API
**URL**: `/api/analytics/json`
- Machine-readable analytics data
- Programmatic access to metrics
- Integration-ready format

## How the System Meets Each Objective

### Objective 1: Resource Allocation
The **Analytics Dashboard** provides:
- Room-by-room utilization percentages
- Capacity vs. actual usage comparison
- Peak usage period identification
- Under/over-utilized resource alerts
- Improvement recommendations

### Objective 2: Timetable Investigation
The system includes:
- Automatic conflict detection engine
- Teacher double-booking prevention
- Room conflict resolution
- Constraint satisfaction reporting
- Schedule quality metrics

### Objective 3: Workload Fairness
The workload analysis engine calculates:
- Teaching hours per faculty member
- Balance status (Fair/Overload/Underutilized)
- Fairness percentage across all faculty
- Expertise-to-course matching rate
- Workload distribution graphs

### Objective 4: Stakeholder Involvement
Multi-role system architecture provides:
- Student timetable access and printing
- Faculty schedule and workload visibility
- Registrar oversight and control
- Admin generation and optimization capabilities
- Real-time updates and reporting

## Technology Stack

- **Backend**: Python 3.11, Flask 2.0+
- **Constraint Solver**: Google OR-Tools (optional)
- **Frontend**: HTML5, CSS3, Jinja2 templates
- **Authentication**: Werkzeug password hashing
- **Database**: In-memory (extensible to SQLite/PostgreSQL)

## Support & Documentation

For issues or questions:
1. Check the demo credentials above
2. Review specific objective compliance at `/objectives`
3. Examine analytics at `/analytics`
4. See technical details in respective source files
