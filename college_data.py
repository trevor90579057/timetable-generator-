# Patta Technical College - Data Models and Management

PROGRAMS = {
    'CS': {
        'name': 'Computer Science',
        'department': 'Engineering',
        'students': 150
    },
    'EC': {
        'name': 'Electronics and Communication',
        'department': 'Engineering',
        'students': 120
    },
    'ME': {
        'name': 'Mechanical Engineering',
        'department': 'Engineering',
        'students': 130
    },
    'CE': {
        'name': 'Civil Engineering',
        'department': 'Engineering',
        'students': 100
    },
    'IT': {
        'name': 'Information Technology',
        'department': 'Engineering',
        'students': 140
    }
}

CLASSROOMS = {
    'A101': {'building': 'Block A', 'capacity': 60, 'type': 'Lecture Hall'},
    'A102': {'building': 'Block A', 'capacity': 60, 'type': 'Lecture Hall'},
    'A103': {'building': 'Block A', 'capacity': 40, 'type': 'Classroom'},
    'B201': {'building': 'Block B', 'capacity': 50, 'type': 'Classroom'},
    'B202': {'building': 'Block B', 'capacity': 50, 'type': 'Classroom'},
    'B203': {'building': 'Block B', 'capacity': 30, 'type': 'Lab'},
    'C301': {'building': 'Block C', 'capacity': 40, 'type': 'Classroom'},
    'C302': {'building': 'Block C', 'capacity': 35, 'type': 'Lab'},
    'CMP301': {'building': 'CS Block', 'capacity': 50, 'type': 'Computer Lab'},
    'CMP302': {'building': 'CS Block', 'capacity': 50, 'type': 'Computer Lab'},
}

INSTRUCTORS = {
    'DR001': {
        'name': 'Dr. Rajesh Kumar',
        'department': 'Computer Science',
        'expertise': ['Data Structures', 'Algorithms', 'Database Systems'],
        'max_hours_per_week': 16,
        'unavailable': [],
        'preferences': ['Morning classes', 'Lab sessions preferred'],
        'has_phd': True,
        'experience_years': 12
    },
    'DR002': {
        'name': 'Prof. Priya Sharma',
        'department': 'Computer Science',
        'expertise': ['Networks', 'Cybersecurity', 'Cloud Computing'],
        'max_hours_per_week': 16,
        'unavailable': ['Friday afternoon'],
        'preferences': ['Afternoon sessions', 'Research time'],
        'has_phd': True,
        'experience_years': 10
    },
    'DR003': {
        'name': 'Assoc. Prof. Arun Singh',
        'department': 'Electronics',
        'expertise': ['Digital Electronics', 'Microprocessors', 'VLSI'],
        'max_hours_per_week': 16,
        'unavailable': ['Wednesday morning'],
        'preferences': ['Lab-based teaching', 'Project work'],
        'has_phd': True,
        'experience_years': 8
    },
    'DR004': {
        'name': 'Dr. Deepak Verma',
        'department': 'Mechanical Engineering',
        'expertise': ['Thermodynamics', 'Mechanics', 'CAD'],
        'max_hours_per_week': 16,
        'unavailable': [],
        'preferences': ['Afternoon classes', 'Design labs'],
        'has_phd': True,
        'experience_years': 11
    },
    'DR005': {
        'name': 'Prof. Neha Gupta',
        'department': 'Civil Engineering',
        'expertise': ['Structural Analysis', 'Surveying', 'Materials'],
        'max_hours_per_week': 16,
        'unavailable': ['Monday afternoon'],
        'preferences': ['Field work integration', 'Case studies'],
        'has_phd': False,
        'experience_years': 7
    },
}

COURSES = {
    'CS101': {
        'code': 'CS101',
        'name': 'Data Structures',
        'program': 'CS',
        'semester': 2,
        'credits': 4,
        'instructor': 'DR001',
        'sessions_per_week': 4,
        'classroom_type': 'Lecture Hall',
        'prerequisites': []
    },
    'CS102': {
        'code': 'CS102',
        'name': 'Algorithms',
        'program': 'CS',
        'semester': 3,
        'credits': 4,
        'instructor': 'DR001',
        'sessions_per_week': 3,
        'classroom_type': 'Lecture Hall',
        'prerequisites': ['CS101']
    },
    'CS201': {
        'code': 'CS201',
        'name': 'Database Systems',
        'program': 'CS',
        'semester': 4,
        'credits': 4,
        'instructor': 'DR001',
        'sessions_per_week': 3,
        'classroom_type': 'Lab',
        'prerequisites': ['CS101']
    },
    'CS301': {
        'code': 'CS301',
        'name': 'Networks',
        'program': 'CS',
        'semester': 5,
        'credits': 3,
        'instructor': 'DR002',
        'sessions_per_week': 3,
        'classroom_type': 'Classroom',
        'prerequisites': []
    },
    'CS302': {
        'code': 'CS302',
        'name': 'Cybersecurity',
        'program': 'CS',
        'semester': 6,
        'credits': 3,
        'instructor': 'DR002',
        'sessions_per_week': 2,
        'classroom_type': 'Computer Lab',
        'prerequisites': ['CS301']
    },
    'EC101': {
        'code': 'EC101',
        'name': 'Digital Electronics',
        'program': 'EC',
        'semester': 2,
        'credits': 3,
        'instructor': 'DR003',
        'sessions_per_week': 3,
        'classroom_type': 'Lab',
        'prerequisites': []
    },
    'EC102': {
        'code': 'EC102',
        'name': 'Microprocessors',
        'program': 'EC',
        'semester': 3,
        'credits': 4,
        'instructor': 'DR003',
        'sessions_per_week': 3,
        'classroom_type': 'Classroom',
        'prerequisites': ['EC101']
    },
    'ME101': {
        'code': 'ME101',
        'name': 'Thermodynamics',
        'program': 'ME',
        'semester': 2,
        'credits': 4,
        'instructor': 'DR004',
        'sessions_per_week': 3,
        'classroom_type': 'Lecture Hall',
        'prerequisites': []
    },
    'CE101': {
        'code': 'CE101',
        'name': 'Structural Analysis',
        'program': 'CE',
        'semester': 3,
        'credits': 4,
        'instructor': 'DR005',
        'sessions_per_week': 3,
        'classroom_type': 'Classroom',
        'prerequisites': []
    },
}

def get_program(program_code):
    return PROGRAMS.get(program_code)

def get_programs():
    return PROGRAMS

def get_classrooms():
    return CLASSROOMS

def get_classrooms_by_type(room_type):
    return {k: v for k, v in CLASSROOMS.items() if v['type'] == room_type}

def get_instructor(instructor_id):
    return INSTRUCTORS.get(instructor_id)

def get_instructors():
    return INSTRUCTORS

def get_course(course_code):
    return COURSES.get(course_code)

def get_courses_by_program(program_code):
    return {k: v for k, v in COURSES.items() if v['program'] == program_code}

def get_all_courses():
    return COURSES


    COURSES_DB = COURSES.copy()  # Persistent storage for CRUD


def add_course(code, name, department, semester, credits, instructor, sessions_per_week, classroom_type, prerequisites=None):
    """Add new course."""
    if code in COURSES_DB:
        return False, "Course code already exists"
    COURSES_DB[code] = {
        'code': code,
        'name': name,
        'department': department,
        'semester': semester,
        'credits': credits,
        'instructor': instructor,
        'sessions_per_week': sessions_per_week,
        'classroom_type': classroom_type,
        'prerequisites': prerequisites or []
    }
    return True, "Course added successfully"



def get_courses():
    """Get all courses (persistent)."""
    return COURSES_DB


def update_course(code, **kwargs):
    """Update course info."""
    if code not in COURSES_DB:
        return False, "Course not found"
    for key, value in kwargs.items():
        COURSES_DB[code][key] = value
    return True, "Course updated successfully"


def delete_course(code):
    """Delete course."""
    if code not in COURSES_DB:
        return False, "Course not found"
    del COURSES_DB[code]
    return True, "Course deleted successfully"

