import json
from datetime import datetime
from collections import defaultdict
from jinja2 import Template
import base64
from io import BytesIO
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from faculty_db import get_faculty
from courses_db import get_courses
from timetables_db import get_active_timetable
from classroom_db import get_classrooms

DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
SLOTS_PER_DAY = 6

def get_timetable_report(department=None, faculty=None):
    """Generate report data."""
    tt = get_active_timetable()
    if not tt:
        return {'error': 'No active timetable'}
    
    data = tt['data']
    faculty_data = get_faculty()
    courses_data = get_courses()
    classrooms = get_classrooms()
    
    reports = {}
    
    if department:
        # Filter by dept
        dept_slots = defaultdict(list)
        for day in DAYS:
            for slot in range(SLOTS_PER_DAY):
                assignment = data.get(day, [None]*SLOTS_PER_DAY)[slot]
                if assignment and courses_data.get(assignment.get('course', ''), {}).get('department') == department:
                    dept_slots[day].append(assignment)
        reports['department'] = dict(dept_slots)
    
    if faculty:
        # Faculty schedule
        faculty_schedule = defaultdict(list)
        for day in DAYS:
            for slot in range(SLOTS_PER_DAY):
                assignment = data.get(day, [None]*SLOTS_PER_DAY)[slot]
                if assignment and assignment.get('teacher') == faculty:
                    faculty_schedule[day].append(assignment)
        reports['faculty'] = dict(faculty_schedule)
    
    # Utilization
    room_usage = defaultdict(int)
    total_slots = len(DAYS) * SLOTS_PER_DAY
    for day in DAYS:
        for slot in range(SLOTS_PER_DAY):
            assignment = data.get(day, [None]*SLOTS_PER_DAY)[slot]
            if assignment and assignment.get('room'):
                room_usage[assignment['room']] += 1
    
    utilization = {room: (count/total_slots*100) for room, count in room_usage.items()}
    reports['utilization'] = utilization
    
    return reports

def export_pdf(report_data, filename='report.pdf'):
    """Export to PDF."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title = Paragraph("Timetable Report", styles['Title'])
    story.append(title)
    story.append(Spacer(1, 12))
    
    # Add table
    data_table = [['Day', 'Slot', 'Course', 'Teacher', 'Room']]
    # Populate based on report_data...
    
    t = Table(data_table)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(t)
    
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

def export_excel(report_data, filename='report.xlsx'):
    """Excel export (requires openpyxl)."""
    df = pd.DataFrame(report_data)
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Report')
    return buffer.getvalue()
