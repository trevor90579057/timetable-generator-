from flask import render_template, session, redirect, url_for
from auth import get_student
from student_enrollments_db import get_student_enrollments
from courses_db import get_courses
from timetables_db import get_active_timetable
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
SLOTS_PER_DAY = 6

@app.route('/student')
def student():
    if 'username' not in session or session.get('role') != 'student':
        return redirect(url_for('login_redirect'))
    
    username = session['username']
    student = get_student(username)
    if not student:
        return "Student not found", 404
    
    # Enrolled courses
    enrollments = get_student_enrollments(username)
    enrolled_courses = []
    for enrollment in enrollments:
        course_code = enrollment['course_code']
        semester = enrollment['semester']
        for course in get_courses():
            if course.get('code') == course_code and course.get('semester') == semester:
                enrolled_courses.append(course)
                break
    
    # Personalized timetable
    active_tt = get_active_timetable()
    student_tt = {}
    if active_tt:
        tt_data = active_tt.get('data', {})
        for day in DAYS:
            student_tt[day] = []
            for slot in range(SLOTS_PER_DAY):
                assignment = tt_data.get(day, [None]*SLOTS_PER_DAY)[slot]
                if assignment:
                    course_code = assignment.get('course', '').split()[0] if assignment.get('course') else ''
                    if course_code in [c.get('code') for c in enrolled_courses]:
                        student_tt[day].append(assignment)
                    else:
                        student_tt[day].append(None)
                else:
                    student_tt[day].append(None)
    
    return render_template('student.html', 
                         username=username,
                         name=session['name'],
                         student=student,
                         enrolled_courses=enrolled_courses,
                         student_tt=student_tt,
                         days=DAYS,
                         slots=range(1, SLOTS_PER_DAY + 1))
