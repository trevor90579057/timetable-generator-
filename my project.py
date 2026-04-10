from flask import Flask, render_template, request, session, redirect, url_for, jsonify
import csv
import csv
from datetime import datetime
from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from scheduler_enhanced import generate_timetable
from auth import authenticate_user, register_user, is_admin, is_student, get_user, add_student, get_all_students, get_student, delete_student, update_student, update_profile, change_password
from student_enrollments_db import get_student_enrollments

from analysis import ScheduleAnalyzer
from college_data import get_classrooms, get_instructors, get_all_courses, get_programs
from courses_db import get_courses, add_course, update_course, delete_course
from faculty_db import get_faculty, add_faculty, update_faculty, delete_faculty
from classroom_db import get_classrooms, add_classroom, update_classroom, delete_classroom
from timetables_db import add_timetable, get_timetables, get_timetable, update_timetable, delete_timetable, publish_timetable, get_active_timetable
import json

from faculty_db import get_faculty_courses
from notifications import get_user_alerts
from timetables_db import get_active_timetable
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
SLOTS_PER_DAY = 6



app = Flask(__name__)
app.secret_key = 'timetable_secret_key_2026'

DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
SLOTS_PER_DAY = 6

def load_events_from_csv(text):
    events = []
    if not text:
        return events
    reader = csv.DictReader(text.splitlines())
    for row in reader:
        course = row.get('course') or row.get('Course') or row.get('name')
        teacher = row.get('teacher') or row.get('Teacher') or ''
        try:
            sessions = int(row.get('sessions') or row.get('Sessions') or 1)
        except ValueError:
            sessions = 1
        if course:
            events.append({'course': course, 'teacher': teacher, 'sessions': sessions})
    return events

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/')
def root():
    return render_template('home.html')

@app.route('/login/<role>', methods=['GET', 'POST'])
def role_login(role):
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        success, user_info = authenticate_user(username, password)
        if success and user_info.get('role') == role:
            session['username'] = username
            session['role'] = role
            session['name'] = user_info.get('name', username)
            if role == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif role == 'student':
                return redirect('/student')
            else:
                return redirect(url_for('dashboard'))
        elif success:
            return render_template('login_form.html', error='Role mismatch for this portal', role=role, demo_cred=f'{role}: {get_demo_cred(role)}')
        else:
            return render_template('login_form.html', error='Invalid username or password', role=role, demo_cred=f'{role}: {get_demo_cred(role)}')
    return render_template('login_form.html', role=role, demo_cred=f'{role}: {get_demo_cred(role)}')

def get_demo_cred(role):
    creds = {
        'admin': 'admin / admin123',
        'faculty': 'faculty1 / faculty123', 
        'student': 'student_cs001 / student123'
    }
    return creds.get(role, 'Contact admin')

@app.route('/login', methods=['GET'])
def login_redirect():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    role = request.form.get('role', 'admin')
    return redirect(url_for('role_login', role=role))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login_redirect'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login_redirect'))
    role = session.get('role')
    if role == 'admin':
        return redirect(url_for('admin_dashboard'))
    elif role == 'faculty':
        return redirect('/faculty')
    elif role == 'student':
        return redirect(url_for('student'))
    else:
        return redirect(url_for('profile'))

@app.route('/student')
def student_dashboard():
    if 'username' not in session or session.get('role') != 'student':
        return redirect(url_for('login_redirect'))
    
    username = session['username']
    user = get_user(username)
    all_courses = get_courses()
    alerts = get_user_alerts(username)
    
    # Enrolled courses
    enrollments = get_student_enrollments(username)
    enrolled_codes = [e['course_code'] for e in enrollments]
    enrolled_courses = [c for c in all_courses.values() if c['code'] in enrolled_codes]
    
    # Full timetable
    active_tt = get_active_timetable()
    full_tt = {}
    if active_tt:
        tt_data = active_tt['data']
        for day in DAYS:
            full_tt[day] = tt_data.get(day, [None]*SLOTS_PER_DAY)
    
    # Personalized TT list of lists for template
    student_tt = {}
    for day in DAYS:
        day_slots = full_tt.get(day, [None]*SLOTS_PER_DAY)
        student_tt[day] = [slot if slot and slot.get('course', '').split()[0] in enrolled_codes else None for slot in day_slots]
    
    return render_template('student.html', 
                         username=username,
                         name=session['name'],
                         user=user,
                         student_tt=student_tt,
                         enrolled_courses=enrolled_courses,
                         days=DAYS,
                         slots=range(1, SLOTS_PER_DAY + 1),
                         alerts=alerts)

@app.route('/faculty')
def faculty_dashboard():
    if 'username' not in session or session.get('role') != 'faculty':
        return redirect(url_for('login_redirect'))
    
    username = session['username']
    faculty = get_faculty().get(username, {})
    
    # Get active timetable
    active_tt = get_active_timetable()
    schedule = {}
    total_slots = 0
    free_slots = 0
    
    if active_tt:
        tt_data = active_tt['data']
        for day in DAYS:
            schedule[day] = []
            for slot in range(SLOTS_PER_DAY):
                assignment = tt_data.get(day, [None]*SLOTS_PER_DAY)[slot]
                if assignment and assignment.get('teacher') == username:
                    schedule[day].append(assignment)
                    total_slots += 1
                else:
                    schedule[day].append(None)
                    free_slots += 1
    
    # Assigned courses
    assigned_courses = get_faculty_courses(username)
    
    return render_template('faculty.html', 
                         username=username, 
                         name=session['name'],
                         faculty=faculty,
                         schedule=schedule,
                         assigned_courses=assigned_courses,
                         total_slots=total_slots,
                         free_slots=free_slots)

@app.route('/admin')
def admin_dashboard():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    from reporting import get_timetable_report
    reports = get_timetable_report()
    return render_template('admin.html', username=session['username'], name=session['name'], days=DAYS, slots=range(1, SLOTS_PER_DAY + 1), reports=reports)

@app.route('/admin/report')
def admin_report():
    department = request.args.get('dept')
    faculty = request.args.get('faculty')
    report_data = get_timetable_report(department=department, faculty=faculty)
    return jsonify(report_data)

@app.route('/admin/export/pdf')
def export_pdf():
    data = request.args.to_dict()
    pdf_data = export_pdf(data)
    return Response(pdf_data, mimetype='application/pdf', headers={'Content-Disposition': 'attachment; filename=timetable_report.pdf'})

@app.route('/admin/export/excel')
def export_excel():
    data = request.args.to_dict()
    excel_data = export_excel(data)
    return Response(excel_data, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', headers={'Content-Disposition': 'attachment; filename=timetable_report.xlsx'})

@app.route('/admin/timetables')
def admin_timetables():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    timetables = get_timetables()
    alerts = get_user_alerts(session['username'])
    return render_template('timetables.html', timetables=timetables, username=session['username'], name=session['name'], alerts=alerts)

@app.route('/admin/faculty', methods=['GET', 'POST'])
def admin_faculty():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    faculty = get_faculty()
    success = request.args.get('success') == 'true'
    message = request.args.get('message', '')
    
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            code = request.form.get('code').strip()
            name = request.form.get('name').strip()
            department = request.form.get('department')
            expertise_str = request.form.get('expertise', '')
            expertise = [e.strip() for e in expertise_str.split(',') if e.strip()] if expertise_str else []
            max_hours = int(request.form.get('max_hours', 16))
            preferred_str = request.form.get('preferred_slots', '')
            preferred = json.loads(preferred_str) if preferred_str else []
            unavailable_str = request.form.get('unavailable_slots', '')
            unavailable = json.loads(unavailable_str) if unavailable_str else []
            
            success_add, msg = add_faculty(code, name, department, expertise, max_hours, preferred, unavailable)
            return redirect(url_for('admin_faculty', success=str(success_add).lower(), message=msg))
        elif action == 'delete':
            code = request.form.get('code')
            success_del, msg = delete_faculty(code)
            return redirect(url_for('admin_faculty', success=str(success_del).lower(), message=msg))
    
    return render_template('faculty_management.html', faculty=faculty, success=success, message=message)

@app.route('/admin/classrooms', methods=['GET', 'POST'])
def admin_classrooms():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    classrooms = get_classrooms()
    success = request.args.get('success') == 'true'
    message = request.args.get('message', '')
    
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            code = request.form.get('code').strip()
            name = request.form.get('name').strip()
            building = request.form.get('building')
            capacity = int(request.form.get('capacity'))
            room_type = request.form.get('room_type')
            equipment_str = request.form.get('equipment', '')
            equipment = [e.strip() for e in equipment_str.split(',') if e.strip()] if equipment_str else []
            available_str = request.form.get('available_slots', '')
            available_slots = json.loads(available_str) if available_str else []
            
            success_add, msg = add_classroom(code, name, building, capacity, room_type, equipment, available_slots)
            return redirect(url_for('admin_classrooms', success=str(success_add).lower(), message=msg))
        elif action == 'delete':
            code = request.form.get('code')
            success_del, msg = delete_classroom(code)
            return redirect(url_for('admin_classrooms', success=str(success_del).lower(), message=msg))
    
    return render_template('classroom_management.html', classrooms=classrooms, success=success, message=message)

@app.route('/admin/courses', methods=['GET', 'POST'])
def admin_courses():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    courses = get_courses()
    success = request.args.get('success') == 'true'
    message = request.args.get('message', '')
    
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            code = request.form.get('code').strip()
            name = request.form.get('name').strip()
            department = request.form.get('department')
            semester = int(request.form.get('semester'))

            credits = int(request.form.get('credits'))
            instructor = request.form.get('instructor')
            sessions_per_week = int(request.form.get('sessions_per_week'))
            classroom_type = request.form.get('classroom_type')
            prereqs = [p.strip() for p in request.form.get('prerequisites', '').split(',') if p.strip()]
            
            success_add, msg = add_course(code, name, department, semester, credits, instructor, sessions_per_week, classroom_type, prereqs)

            return redirect(url_for('admin_courses', success=str(success_add).lower(), message=msg))
        
        elif action == 'delete':
            code = request.form.get('code')
            success_del, msg = delete_course(code)
            return redirect(url_for('admin_courses', success=str(success_del).lower(), message=msg))
    
    return render_template('courses.html', courses=courses, success=success, message=message)


@app.route('/admin/timetable/<tt_id>/view')
def view_timetable(tt_id):
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    timetable = get_timetable(tt_id)
    if not timetable:
        return "Timetable not found", 404
    
    courses = get_courses()
    days_list = DAYS
    
    return render_template('admin.html', 
                         result={'best': timetable['data']},
                         timetable=timetable,
                         courses=courses,
                         days=days_list, 
                         slots=range(1, SLOTS_PER_DAY + 1), 
                         username=session['username'], 
                         name=session['name'])

@app.route('/admin/timetable/<tt_id>/edit', methods=['GET', 'POST'])
def edit_timetable(tt_id):
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    from courses_db import get_courses
    courses = get_courses()
    
    timetable = get_timetable(tt_id)
    if not timetable:
        return "Timetable not found", 404
    
    if request.method == 'POST':
        # Save edited data
        new_data = {}
        for day in DAYS:
            new_data[day] = []
            for slot in range(SLOTS_PER_DAY):
                course_code = request.form.get(f'slot_{day}_{slot+1}')
                new_data[day].append({'course_code': course_code, 'course': courses.get(course_code, {}).get('name', ''), 'teacher': '', 'room': ''} if course_code else None)
        
        update_timetable(tt_id, {'data': new_data})
        return redirect(url_for('admin_timetables'))
    
    return render_template('timetable_edit.html', timetable=timetable, courses=courses, days=DAYS)

@app.route('/admin/timetables/<tt_id>/publish')
def publish_timetable_route(tt_id):
    publish_timetable(tt_id)
    return redirect(url_for('admin_timetables'))

@app.route('/admin/timetables/<tt_id>/archive')
def archive_timetable(tt_id):
    delete_timetable(tt_id)
    return redirect(url_for('admin_timetables'))

@app.route('/admin/generate', methods=['GET', 'POST'])
def admin_generate():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    semester = int(request.form.get('semester', 1))
    variants = int(request.form.get('variants', 1))
    use_sample = request.form.get('use_sample') == '1'  # Fix checkbox
    uploaded = request.files.get('csvfile')
    
    events = []
    if use_sample:
        try:
            with open('sample_data.csv', 'r', encoding='utf-8') as fh:
                text = fh.read()
            events = load_events_from_csv(text)
            print(f"[DEBUG] Loaded {len(events)} events from sample")
        except Exception as e:
            print(f"[ERROR] Sample data load: {e}")
    elif uploaded and uploaded.filename:
        text = uploaded.stream.read().decode('utf-8')
        events = load_events_from_csv(text)
        print(f"[DEBUG] Loaded {len(events)} from upload")
    
    print(f"[DEBUG] Generating with semester={semester}, variants={variants}, events={len(events)}")
    result = generate_timetable(events=events, semester=semester, variants=variants)
    
    # Auto-save as draft
    if result and result.get('best'):
        tt_id = f"TT_AUTO_{datetime.now().strftime('%Y%m%d_%H%M')}"
        add_timetable(result['best'], semester)
    
    return render_template('admin.html', 
                         result=result,
                         days=DAYS, 
                         slots=range(1, SLOTS_PER_DAY + 1), 
                         username=session['username'], 
                         name=session['name'])

@app.route('/admin/students')
def admin_students():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    students = get_all_students()
    return render_template('students.html', students=students, username=session['username'], name=session['name'])

@app.route('/admin/students/add', methods=['GET', 'POST'])
def admin_add_student():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_redirect'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        program = request.form.get('program', 'CS')
        semester = int(request.form.get('semester', 1))
        
        success, message = add_student(username, password, name, email, program, semester)
        
        if success:
            return render_template('add_student.html', 
                                 username=session['username'], 
                                 name=session['name'],
                                 success=True,
                                 message=message,
                                 student_username=username)
        else:
            return render_template('add_student.html',
                                 username=session['username'],
                                 name=session['name'],
                                 success=False,
                                 message=message)
    
    return render_template('add_student.html', username=session['username'], name=session['name'])


@app.route('/profile', methods=['GET'])
def profile():
    if 'username' not in session:
        return redirect(url_for('login_redirect'))
    username = session['username']
    user = get_user(username)
    if not user:
        return redirect(url_for('login_redirect'))
    return render_template('profile.html', username=username, name=session['name'], user=user)


@app.route('/profile/update', methods=['POST'])
def profile_update():
    if 'username' not in session:
        return redirect(url_for('login_redirect'))
    username = session['username']
    name = request.form.get('name')
    email = request.form.get('email')
    program = request.form.get('program')
    semester = request.form.get('semester')
    
    kwargs = {k: v for k, v in [('name', name), ('email', email), ('program', program), ('semester', semester)] if v}
    success, message = update_profile(username, **kwargs)
    
    session['name'] = name or session['name']
    return render_template('profile.html', username=username, name=session['name'], user=get_user(username), message=message, success=success)


@app.route('/profile/change_password', methods=['POST'])
def profile_change_password():
    if 'username' not in session:
        return redirect(url_for('login_redirect'))
    username = session['username']
    current_password = request.form.get('current_password')
    new_password = request.form.get('new_password')
    
    success, message = change_password(username, current_password, new_password)
    return render_template('profile.html', username=username, name=session['name'], user=get_user(username), message=message, success=success)


@app.route('/forgot_password', methods=['GET', 'POST'])

def forgot_password():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        
        # First find user by username
        user = get_user(username)
        if not user:
            return render_template('forgot_password.html', message="User not found", success=False)
        
        # Verify email matches
        if user.get('email') != email:
            return render_template('forgot_password.html', message="Email does not match our records", success=False)
        
        # Initiate reset
        success, msg = initiate_password_reset(username)
        return render_template('forgot_password.html', message=msg, success=success)
    
    return render_template('forgot_password.html')


@app.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    if request.method == 'POST':
        new_password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        
        if new_password != confirm_password:
            return render_template('reset_password.html', token=token, message="Passwords do not match", success=False)
        
        if len(new_password) < 6:
            return render_template('reset_password.html', token=token, message="Password must be at least 6 characters", success=False)
        
        success, msg = complete_password_reset(token, new_password)
        return render_template('reset_password.html', token=token, message=msg, success=success)
    
    return render_template('reset_password.html', token=token)


from auth import initiate_password_reset, complete_password_reset, get_user, update_profile, change_password  # Add new imports


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)


