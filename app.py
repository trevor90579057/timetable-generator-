from flask import Flask, render_template, request, session, redirect, url_for, jsonify
import csv
from scheduler import generate_timetable
from auth import authenticate_user, register_user, is_admin, is_student, get_user, add_student, get_all_students, get_student, delete_student, update_student
from analysis import ScheduleAnalyzer
from college_data import get_classrooms, get_instructors, get_all_courses, get_programs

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


@app.route('/home')\ndef home():\n    return render_template('home.html')\n\n@app.route('/about')\ndef about():\n    return render_template('about.html')\n\n@app.route('/contact')\ndef contact():\n    return render_template('contact.html')\n\n@app.route('/', defaults={'path': ''})\ndef root():\n    return render_template('home.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        success, user_info = authenticate_user(username, password)
        if success:
            session['username'] = username
            session['role'] = user_info['role']
            session['name'] = user_info['name']
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid username or password')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    username = session['username']
    role = session.get('role')
    if role == 'admin':
        return redirect(url_for('admin_dashboard'))
    else:
        return redirect(url_for('student_dashboard'))


@app.route('/admin')
def admin_dashboard():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    return render_template('admin.html', username=session['username'], name=session['name'], days=DAYS, slots=range(1, SLOTS_PER_DAY + 1))


@app.route('/admin/generate', methods=['POST'])
def admin_generate():
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    use_sample = request.form.get('use_sample')
    uploaded = request.files.get('csvfile')
    num_rooms = int(request.form.get('num_rooms', 3))
    
    if use_sample:
        with open('sample_data.csv', 'r', encoding='utf-8') as fh:
            text = fh.read()
    elif uploaded and uploaded.filename:
        text = uploaded.stream.read().decode('utf-8')
    else:
        text = ''
    
    events = load_events_from_csv(text) if text else []
    tt = generate_timetable(events, rooms=num_rooms, days=DAYS, slots_per_day=SLOTS_PER_DAY)
    return render_template('admin.html', timetable=tt, days=DAYS, slots=range(1, SLOTS_PER_DAY + 1), events=events, username=session['username'], name=session['name'])


@app.route('/admin/students')
def admin_students():
    """View all registered students."""
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    students = get_all_students()
    return render_template('students.html', students=students, username=session['username'], name=session['name'])


@app.route('/admin/students/add', methods=['GET', 'POST'])
def admin_add_student():
    """Add a new student user."""
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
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


@app.route('/admin/students/delete/<student_username>', methods=['POST'])
def admin_delete_student(student_username):
    """Delete a student user."""
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    success, message = delete_student(student_username)
    
    if request.headers.get('Accept') == 'application/json':
        return jsonify({'success': success, 'message': message})
    
    return redirect(url_for('admin_students'))


@app.route('/admin/students/edit/<student_username>', methods=['GET', 'POST'])
def admin_edit_student(student_username):
    """Edit student information."""
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    student = get_student(student_username)
    if not student:
        return redirect(url_for('admin_students'))
    
    if request.method == 'POST':
        name = request.form.get('name', student.get('name')).strip()
        email = request.form.get('email', student.get('email')).strip()
        program = request.form.get('program', student.get('program', 'CS'))
        semester = int(request.form.get('semester', student.get('semester', 1)))
        
        success, message = update_student(student_username, name, email, program, semester)
        
        if success:
            return render_template('edit_student.html',
                                 student_username=student_username,
                                 student=get_student(student_username),
                                 username=session['username'],
                                 name=session['name'],
                                 success=True,
                                 message=message)
        else:
            return render_template('edit_student.html',
                                 student_username=student_username,
                                 student=student,
                                 username=session['username'],
                                 name=session['name'],
                                 success=False,
                                 message=message)
    
    return render_template('edit_student.html', 
                         student_username=student_username,
                         student=student,
                         username=session['username'],
                         name=session['name'])


@app.route('/student')
def student_dashboard():
    # Allow both students and faculty to view the student-style dashboard
    if 'username' not in session or session.get('role') not in ('student', 'faculty'):
        return redirect(url_for('login'))
    # Load a sample timetable for the student
    with open('sample_data.csv', 'r', encoding='utf-8') as fh:
        text = fh.read()
    events = load_events_from_csv(text)
    tt = generate_timetable(events, rooms=3, days=DAYS, slots_per_day=SLOTS_PER_DAY)
    return render_template('student.html', timetable=tt, days=DAYS, slots=range(1, SLOTS_PER_DAY + 1), username=session['username'], name=session['name'])


@app.route('/analytics')
def analytics():
    """Display comprehensive analytics on resource allocation and fairness."""
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    # Load sample timetable for analysis
    with open('sample_data.csv', 'r', encoding='utf-8') as fh:
        text = fh.read()
    events = load_events_from_csv(text)
    timetable = generate_timetable(events, rooms=3, days=DAYS, slots_per_day=SLOTS_PER_DAY)
    
    # Perform analysis
    analyzer = ScheduleAnalyzer(timetable, get_all_courses(), get_instructors(), get_classrooms())
    
    classroom_util = analyzer.get_classroom_utilization()
    faculty_workload = analyzer.get_faculty_workload()
    conflicts = analyzer.detect_conflicts()
    expertise = analyzer.get_expertise_matching()
    programs = analyzer.get_program_analysis(get_programs())
    metrics = analyzer.get_overall_metrics()
    
    return render_template('analytics.html', 
                         classroom_util=classroom_util,
                         faculty_workload=faculty_workload,
                         conflicts=conflicts,
                         expertise=expertise,
                         programs=programs,
                         metrics=metrics,
                         username=session['username'],
                         name=session['name'])


@app.route('/api/analytics/json')
def analytics_json():
    """API endpoint for analytics data in JSON format."""
    if 'username' not in session or session.get('role') != 'admin':
        return jsonify({'error': 'Unauthorized'}), 401
    
    with open('sample_data.csv', 'r', encoding='utf-8') as fh:
        text = fh.read()
    events = load_events_from_csv(text)
    timetable = generate_timetable(events, rooms=3, days=DAYS, slots_per_day=SLOTS_PER_DAY)
    
    analyzer = ScheduleAnalyzer(timetable, get_all_courses(), get_instructors(), get_classrooms())
    metrics = analyzer.get_overall_metrics()
    
    return jsonify(metrics)


@app.route('/objectives')
def objectives():
    """Display system compliance with stated objectives."""
    if 'username' not in session or session.get('role') != 'admin':
        return redirect(url_for('login'))
    
    with open('sample_data.csv', 'r', encoding='utf-8') as fh:
        text = fh.read()
    events = load_events_from_csv(text)
    timetable = generate_timetable(events, rooms=3, days=DAYS, slots_per_day=SLOTS_PER_DAY)
    
    analyzer = ScheduleAnalyzer(timetable, get_all_courses(), get_instructors(), get_classrooms())
    
    objectives_compliance = {
        'objective_1': {
            'title': 'Investigate Current Resource Allocation',
            'description': 'Analyze classrooms, faculty, and time-slots utilization',
            'data': analyzer.get_classroom_utilization(),
            'status': 'Complete'
        },
        'objective_2': {
            'title': 'Investigate Current Timetabling System',
            'description': 'Detect conflicts and inefficiencies in the current schedule',
            'data': analyzer.detect_conflicts(),
            'status': 'Complete',
            'conflicts_found': analyzer.detect_conflicts()['total_conflicts']
        },
        'objective_3': {
            'title': 'Fair Distribution of Workload',
            'description': 'Analyze workload distribution among faculty with preferences and expertise consideration',
            'data': analyzer.get_faculty_workload(),
            'expertise_analysis': analyzer.get_expertise_matching(),
            'status': 'Complete'
        },
        'objective_4': {
            'title': 'Stakeholder Involvement',
            'description': 'Multiple user roles (Admin, Faculty, Registrar, Students) involved in schedule management',
            'stakeholders': {
                'students': 'Access personalized timetables',
                'faculty': 'View teaching schedules and expertise matching',
                'registrar': 'Oversee schedules and make adjustments',
                'admin': 'Generate and optimize timetables'
            },
            'status': 'Complete'
        }
    }
    
    return render_template('objectives.html',
                         objectives_compliance=objectives_compliance,
                         username=session['username'],
                         name=session['name'])


if __name__ == '__main__':
    # Bind to 0.0.0.0 for broad accessibility, including localhost
    app.run(host='0.0.0.0', port=8080, debug=True)
