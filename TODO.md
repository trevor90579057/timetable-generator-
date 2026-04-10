# Student Portal Implementation Plan

**Information Gathered:**
- Current: templates/student.html (basic timetable/courses, print)
- app_fixed.py has /student redirect, no student_db.py (use auth get_user)
- Features needed: enrolled courses, personalized TT, search/filter, download/print, course details
- Dependencies: get_active_timetable(), get_courses(), get_student(username)

**Plan:**
1. student_enrollments_db.py - JSON CRUD for student-course mapping
2. templates/student.html - Add tabs/search/filter/print/course modal
3. app_fixed.py - Enhance /student route with all data
4. templates/student_courses.html, student_timetable.html - Separate tabs

**Dependent Files to Edit:**
- app_fixed.py (/student route)
- templates/student.html (main dashboard)
- auth.py (add get_student_enrollments if needed)

**Follow-up Steps:**
1. Create student_enrollments_db.py + sample data
2. Test student_cs001 login
3. Add sample enrollments
4. Server reload test
