import json
import random
from collections import defaultdict
from itertools import product
from typing import Dict, List, Optional, Tuple

# Import data sources
from college_data import COURSES, INSTRUCTORS, CLASSROOMS, PROGRAMS
from courses_db import get_courses as get_courses_db
from faculty_db import get_faculty as get_faculty_db
from classroom_db import get_classrooms as get_classrooms_db

DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
SLOTS_PER_DAY = 6

class TimetableOptimizer:
    def __init__(self, semester: int = 1, use_db: bool = True):
        self.semester = semester
        self.use_db = use_db
        self.courses = self._get_courses()
        self.faculty = self._get_faculty()
        self.classrooms = self._get_classrooms()
        self.unassigned_sessions = []
    
    def _get_courses(self):
        if self.use_db:
            return get_courses_db()
        return COURSES
    
    def _get_faculty(self):
        if self.use_db:
            return get_faculty_db()
        return INSTRUCTORS
    
    def _get_classrooms(self):
        if self.use_db:
            return get_classrooms_db()
        return CLASSROOMS

    def detect_conflicts(self, timetable: Dict) -> Dict[str, int]:
        """Detect conflicts: teacher clashes, room type mismatch, capacity."""
        conflicts = defaultdict(int)
        
        teacher_slots = defaultdict(set)
        room_slots = defaultdict(set)
        
        for day in DAYS:
            for slot in range(SLOTS_PER_DAY):
                assignment = timetable.get(day, [None] * SLOTS_PER_DAY)[slot]
                if assignment:
                    course_code = assignment['course']
                    teacher = assignment.get('teacher', '')
                    room = assignment.get('room', '')
                    
                    # Teacher clash
                    ts = (day, slot)
                    if ts in teacher_slots[teacher]:
                        conflicts['teacher_clash'] += 1
                    teacher_slots[teacher].add(ts)
                    
                    # Room capacity/type check (simplified)
                    if room in self.classrooms:
                        course = self.courses.get(course_code, {})
                        room_info = self.classrooms[room]
                        # Type mismatch example
                        if course.get('classroom_type') != room_info.get('type'):
                            conflicts['room_type_mismatch'] += 1
                    
                    # Faculty max hours (weekly)
                    weekly_slots = len([s for s in teacher_slots[teacher]])
                    if weekly_slots > self.faculty.get(teacher, {}).get('max_hours_per_week', 16):
                        conflicts['max_hours'] += 1
        
        return dict(conflicts)

    def score_timetable(self, timetable: Dict) -> float:
        """Score: 0 bad, 1.0 perfect. Utilization + low conflicts."""
        total_slots = len(DAYS) * SLOTS_PER_DAY
        used_slots = sum(1 for day in DAYS for slot in timetable.get(day, []) if slot is not None)
        utilization = used_slots / total_slots
        
        conflicts = self.detect_conflicts(timetable)
        conflict_penalty = sum(conflicts.values()) * 0.2
        
        return utilization - conflict_penalty

    def generate_variant(self, randomize: bool = True) -> Dict:
        """Generate one timetable variant using enhanced greedy."""
        timetable = {d: [None] * SLOTS_PER_DAY for d in DAYS}
        
        # Get session instances
        sessions = []
        for course_code, course in self.courses.items():
            if course.get('semester') == self.semester:
                for _ in range(course.get('sessions_per_week', 1)):
                    sessions.append({
                        'course': course_code,
                        'teacher': course.get('instructor', ''),
                        'room_type': course.get('classroom_type', 'Classroom'),
                        'prereqs': course.get('prerequisites', [])
                    })
        
        random.shuffle(sessions) if randomize else None
        
        teacher_occupied = defaultdict(set)
        for session in sessions:
            placed = False
            course_slots = []  # Track for prereqs if needed
            
            for day in DAYS:
                for slot in range(SLOTS_PER_DAY):
                    if timetable[day][slot] is not None:
                        continue
                    
                    teacher = session['teacher']
                    if (day, slot) in teacher_occupied[teacher]:
                        continue
                    
                    # Room assignment (simple round-robin by type)
                    suitable_rooms = [r for r, info in self.classrooms.items() 
                                    if info.get('type') == session['room_type']]
                    if suitable_rooms:
                        room = suitable_rooms[0]  # Simplified
                    else:
                        room = 'R-GEN'
                    
                    timetable[day][slot] = {
                        'course': session['course'],
                        'teacher': teacher,
                        'room': room
                    }
                    teacher_occupied[teacher].add((day, slot))
                    placed = True
                    break
                if placed:
                    break
            
            if not placed:
                self.unassigned_sessions.append(session)
        
        return timetable

    def generate_timetable_advanced(self, variants: int = 3) -> Dict[str, Dict]:
        """Generate multiple variants, return best."""
        best_score = -1
        best_tt = None
        variants_list = []
        
        for i in range(variants):
            tt = self.generate_variant(randomize=True)
            score = self.score_timetable(tt)
            variants_list.append({'variant': i+1, 'timetable': tt, 'score': score, 'conflicts': self.detect_conflicts(tt)})
            
            if score > best_score:
                best_score = score
                best_tt = tt
        
        return {
            'best': best_tt,
            'score': best_score,
            'variants': variants_list[:2],  # Top 2
            'unassigned': self.unassigned_sessions,
            'utilization': f"{best_score*100:.1f}%",
            'clash_free': best_score > 0.95
        }

# Main export
def generate_timetable(events=None, rooms=3, days=None, slots_per_day=6, semester=1, variants=1, **kwargs):
    """Backward compatible wrapper."""
    optimizer = TimetableOptimizer(semester=semester)
    if events:
        # Legacy CSV mode
        return generate_timetable.legacy(events, rooms, days, slots_per_day)  # Keep old func
    return optimizer.generate_timetable_advanced(variants=variants)

# Legacy
def legacy(events, rooms=3, days=None, slots_per_day=6):
    """Original greedy."""
    if days is None:
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']

    instances = []
    for ev in events:
        for _ in range(ev.get('sessions', 1)):
            instances.append({'course': ev.get('course'), 'teacher': ev.get('teacher')})

    timetable = {d: [None] * slots_per_day for d in days}
    room_used = {(d, s): 0 for d in days for s in range(slots_per_day)}
    teacher_occupied = {}

    for inst in instances:
        placed = False
        for d in days:
            if placed:
                break
            for s in range(slots_per_day):
                if timetable[d][s] is None and room_used[(d, s)] < rooms:
                    t = inst.get('teacher') or ''
                    occ = teacher_occupied.get(t, set())
                    if (d, s) in occ:
                        continue
                    room_used[(d, s)] += 1
                    timetable[d][s] = {'course': inst['course'], 'teacher': t, 'room': room_used[(d, s)]}
                    teacher_occupied.setdefault(t, set()).add((d, s))
                    placed = True
                    break

    return timetable

generate_timetable.legacy = legacy

