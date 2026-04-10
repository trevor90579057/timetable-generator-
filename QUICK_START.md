# Quick Start Guide - Objectives Compliance

## 🚀 Getting Started

### 1. Start the Application

```powershell
# From workspace folder
.\run.ps1
```

Or manually:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Application starts at **http://localhost:5000**

---

## 📋 Accessing Objectives Compliance

### Main Objectives Dashboard
**URL**: http://localhost:5000/objectives
**Role**: Admin only
**Description**: Comprehensive view of all 4 system objectives and compliance evidence

### Navigation from Admin Panel
1. Login: http://localhost:5000/login
2. Use Admin Credentials:
   - **Username**: `admin`
   - **Password**: `admin123`
3. From dashboard navigation, click **"Objectives"** link

---

## 📊 What Each Objective Shows

### Objective 1: Resource Allocation Investigation
**Access**: Admin Dashboard → Objectives → Objective 1 section

**Shows**:
- Number of classrooms being tracked (10)
- Number of faculty members monitored (5+)
- Room utilization statistics
- Summary table with individual room data

**Key Metrics**:
- Average room utilization percentage
- Classroom capacity vs. actual usage
- Facility efficiency status

---

### Objective 2: Timetabling System Investigation
**Access**: Admin Dashboard → Objectives → Objective 2 section

**Shows**:
- Conflicts detected in current schedule
- System constraints being enforced (10+)
- Conflict types being detected

**Key Metrics**:
- Total conflicts found (0 = optimal schedule)
- Types of conflicts prevented
- Constraint satisfaction level

---

### Objective 3: Fair Workload Distribution
**Access**: Admin Dashboard → Objectives → Objective 3 section

**Shows**:
- Faculty workload breakdown
- Workload balance status per instructor
- Expertise matching analysis
- Visual progress bars for each faculty member

**Key Metrics**:
- Workload percentage per faculty (0-200%)
- Balance status (Fair/Overload/Underutilized)
- Expertise matching rate
- Number of courses analyzed

**Status Indicators**:
- 🟢 Green: Fair (80-100% utilization)
- 🔴 Red: Overload (>100% utilization)
- 🟡 Yellow: Underutilized (<80% utilization)

---

### Objective 4: Stakeholder Involvement
**Access**: Admin Dashboard → Objectives → Objective 4 section

**Shows**:
- Descriptions of each stakeholder's role
- Features available to each role
- Role-based access features

**Stakeholders Included**:
- 🎓 **Students**: View personal timetables
- 👨‍🏫 **Faculty**: Track assignments and workload
- 📋 **Registrar**: Oversee and manage schedules
- 🔧 **Admin**: Generate and optimize timetables

---

## 🔍 Advanced Analytics

### Detailed Analytics Dashboard
**URL**: http://localhost:5000/analytics
**Role**: Admin only

**Contains**:
1. **Classroom Resource Utilization**
   - Room-by-room utilization percentages
   - Capacity analysis
   - Status summary

2. **Faculty Workload Distribution**
   - Teaching hours per faculty
   - Workload percentage
   - Balance status
   - Fairness metrics

3. **Course-Instructor Expertise Matching**
   - Perfect matches
   - Partial matches
   - Mismatches
   - Overall matching rate

4. **Scheduling Conflicts & Issues**
   - Conflict listing
   - Types of conflicts
   - Auto-generated recommendations

5. **System Recommendations**
   - Actionable improvement suggestions
   - Resource optimization tips
   - Workload balancing recommendations

---

## 🎓 Testing Different Roles

### Admin User
**Credentials**:
- Username: `admin`
- Password: `admin123`

**Access**:
- Full dashboard
- Analytics view
- Objectives compliance
- Timetable generation
- All configuration options

### Student User
**Credentials**:
- Username: `student_cs001`
- Password: `student123`

**Access**:
- Personal timetable only
- Print/download schedule
- View class details
- See instructor information

### Faculty User
**Credentials**:
- Username: `faculty_mr_a`
- Password: `faculty123`

**Access**:
- Personal teaching schedule
- Workload summary
- Enrolled students information
- Teaching hours record

---

## 📈 Key Performance Indicators

### System Efficiency Score (0-100)
**Calculation**: Average of:
- Average room utilization (%)
- Faculty workload fairness (%)
- Expertise matching rate (%)

**Target**: >85% indicates effective scheduling

### Fairness Percentage (0-100%)
- Percentage of faculty with balanced workload
- Balanced = 80-100% utilization of max hours
- Target: 100% (all faculty fairly loaded)

### Expertise Matching Rate (0-100%)
- Percentage of courses with good instructor alignment
- Includes perfect and partial matches
- Target: >90%

### Conflict Count (0 = optimal)
- Number of scheduling conflicts detected
- Includes teacher double-bookings, room conflicts
- Target: 0 conflicts

---

## 🛠️ Generating Timetables

### Step 1: Access Admin Dashboard
Login with admin credentials and navigate to `/admin`

### Step 2: Configure Parameters
- **Use Sample Data**: Toggle to use built-in sample data
- **CSV Upload**: Upload custom course list (alternative to sample)
- **Room Count**: Specify number of available classrooms (3-10)

### Step 3: Generate Schedule
Click "Generate Timetable"

### Step 4: View Results
- System generates conflict-free schedule
- Displays in weekly calendar format
- Shows room assignments, time-slots, instructor names

### Step 5: Analyze Results
- Navigate to `/analytics` to see metrics
- Navigate to `/objectives` to verify objective compliance

---

## 📊 Understanding the Compliance Evidence

### Objective Compliance Checkmark (✓)
Each objective shows ✓ **Implemented** status indicating:
- Feature is active in the system
- Metrics are being calculated
- Evidence data is available
- Compliance can be verified

### Evidence Sources

**Objective 1 Evidence**:
- Classroom utilization analytics
- Room-by-room usage statistics
- Faculty allocation reports
- Time-slot efficiency metrics

**Objective 2 Evidence**:
- Conflict detection log
- System constraint enforcement
- Schedule quality score
- Conflict prevention validation

**Objective 3 Evidence**:
- Workload distribution table
- Fairness percentage metric
- Expertise matching analysis
- Balance status per faculty

**Objective 4 Evidence**:
- Multi-role user system
- Role-based dashboards
- Stakeholder-specific features
- Access control matrix

---

## 🔗 Important Links

| Feature | URL | Access |
|---------|-----|--------|
| Login | http://localhost:5000/login | Public |
| Admin Dashboard | http://localhost:5000/admin | Admin only |
| Student Portal | http://localhost:5000/student | Student only |
| Analytics | http://localhost:5000/analytics | Admin only |
| Objectives | http://localhost:5000/objectives | Admin only |
| API (JSON) | http://localhost:5000/api/analytics/json | Admin only |

---

## ❓ Troubleshooting

### Flask App Not Starting
```powershell
# Verify Python is installed
python --version

# Check dependencies
pip list | findstr Flask

# Re-install requirements
pip install -r requirements.txt
```

### Routes Not Found
- Ensure you're logged in with correct role
- Check URL spelling (case-sensitive)
- Clear browser cache (Ctrl+F5)

### Templates Not Rendering
- Verify `templates/` folder exists with all HTML files
- Check Flask debug output for template errors
- Ensure Jinja2 syntax is correct in HTML files

### Data Not Displaying
- Verify `college_data.py` has valid data definitions
- Check `analysis.py` ScheduleAnalyzer class
- Ensure timetable was generated before viewing analytics

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `README.md` | Main system documentation |
| `README_OBJECTIVES.md` | Comprehensive objectives documentation |
| `OBJECTIVES_ALIGNMENT.md` | Detailed alignment evidence |
| `QUICK_START.md` | This file - quick reference guide |

---

## Summary: 4 Objectives Coverage

| # | Objective | Status | Access Path |
|---|-----------|--------|------------|
| 1 | Resource Allocation | ✅ Active | /objectives → Objective 1 |
| 2 | Timetable Investigation | ✅ Active | /objectives → Objective 2 |
| 3 | Workload Fairness | ✅ Active | /objectives → Objective 3 |
| 4 | Stakeholder Involvement | ✅ Active | /objectives → Objective 4 |

**All objectives are implemented, verified, and accessible through the system.**

---

For detailed technical information, see `OBJECTIVES_ALIGNMENT.md`.
