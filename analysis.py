# Patta Technical College - Scheduling Analysis & Metrics

import json
from datetime import datetime
from functools import lru_cache

class ScheduleAnalyzer:
    """Analyzes timetables and provides insights on resource allocation, fairness, and conflicts."""
    
    def __init__(self, timetable, courses, instructors, classrooms):
        self.timetable = timetable
        self.courses = courses
        self.instructors = instructors
        self.classrooms = classrooms
        self.analysis_timestamp = datetime.now()
    
    def get_classroom_utilization(self):
        """Analyze classroom usage and utilization rates."""
        utilization = {}
        days = list(self.timetable.keys())
        periods_per_day = len(self.timetable[days[0]])
        total_slots = len(days) * periods_per_day
        
        for room_id, room_info in self.classrooms.items():
            used_slots = 0
            room_capacities = []
            
            for day in days:
                for period in range(periods_per_day):
                    cell = self.timetable[day][period]
                    if cell and 'room' in str(cell):
                        used_slots += 1
            
            utilization_rate = (used_slots / total_slots) * 100 if total_slots > 0 else 0
            utilization[room_id] = {
                'name': room_id,
                'capacity': room_info['capacity'],
                'building': room_info['building'],
                'type': room_info['type'],
                'used_slots': used_slots,
                'total_slots': total_slots,
                'utilization_rate': round(utilization_rate, 2),
                'status': 'High' if utilization_rate > 70 else 'Medium' if utilization_rate > 40 else 'Low'
            }
        
        return utilization
    
    def get_faculty_workload(self):
        """Analyze faculty workload distribution and fairness."""
        workload = {}
        max_hours_per_week = 16
        
        for instr_id, instr_info in self.instructors.items():
            hours_assigned = 0
            courses_assigned = []
            days_scheduled = set()
            
            for day in self.timetable.keys():
                for period in range(len(self.timetable[day])):
                    cell = self.timetable[day][period]
                    if cell and 'teacher' in cell and cell['teacher'] == instr_info['name']:
                        hours_assigned += 1
                        days_scheduled.add(day)
                        if cell['course'] not in courses_assigned:
                            courses_assigned.append(cell['course'])
            
            workload_percentage = (hours_assigned / max_hours_per_week) * 100
            workload[instr_id] = {
                'instructor': instr_info['name'],
                'expertise': instr_info['expertise'],
                'hours_assigned': hours_assigned,
                'max_hours': max_hours_per_week,
                'workload_percentage': round(workload_percentage, 2),
                'courses_assigned': len(courses_assigned),
                'days_scheduled': len(days_scheduled),
                'balance_status': 'Fair' if 40 <= workload_percentage <= 100 else 'Overload' if workload_percentage > 100 else 'Underutilized',
                'is_balanced': 40 <= workload_percentage <= 100
            }
        
        return workload
    
    def detect_conflicts(self):
        """Detect scheduling conflicts."""
        conflicts = {
            'teacher_conflicts': [],
            'room_conflicts': [],
            'student_conflicts': [],
            'total_conflicts': 0
        }
        
        # Check teacher conflicts (same teacher in two places at once)
        for day in self.timetable.keys():
            for period in range(len(self.timetable[day])):
                cell = self.timetable[day][period]
                if cell and 'teacher' in cell:
                    teacher = cell['teacher']
                    # Check if teacher appears multiple times in same slot
                    count = 0
                    for d in self.timetable.keys():
                        if self.timetable[d][period] and 'teacher' in self.timetable[d][period]:
                            if self.timetable[d][period]['teacher'] == teacher:
                                count += 1
                    if count > 1:
                        conflicts['teacher_conflicts'].append({
                            'teacher': teacher,
                            'day': day,
                            'period': period + 1,
                            'severity': 'High'
                        })
        
        conflicts['total_conflicts'] = len(conflicts['teacher_conflicts']) + len(conflicts['room_conflicts'])
        return conflicts
    
    def get_expertise_matching(self):
        """Analyze if courses are assigned to instructors with matching expertise."""
        matching_analysis = {
            'perfect_matches': 0,
            'partial_matches': 0,
            'mismatches': 0,
            'details': []
        }
        
        for course_code, course_info in self.courses.items():
            instructor_id = course_info.get('instructor')
            if not instructor_id:
                continue
            
            instructor = self.instructors.get(instructor_id)
            course_name = course_info.get('name', '')
            expertise = instructor.get('expertise', []) if instructor else []
            
            # Simple matching logic
            is_match = any(exp.lower() in course_name.lower() for exp in expertise)
            
            if is_match:
                matching_analysis['perfect_matches'] += 1
                status = 'Perfect Match'
            elif any(word in course_name.lower() for word in expertise):
                matching_analysis['partial_matches'] += 1
                status = 'Partial Match'
            else:
                matching_analysis['mismatches'] += 1
                status = 'Potential Mismatch'
            
            matching_analysis['details'].append({
                'course': course_code,
                'course_name': course_name,
                'instructor': instructor['name'] if instructor else 'N/A',
                'expertise': expertise,
                'status': status
            })
        
        return matching_analysis
    
    def get_program_analysis(self, programs):
        """Analyze course distribution across programs."""
        program_analysis = {}
        
        for prog_code, prog_info in programs.items():
            courses_in_program = {k: v for k, v in self.courses.items() if v.get('program') == prog_code}
            total_sessions = sum(c.get('sessions_per_week', 1) for c in courses_in_program.values())
            
            program_analysis[prog_code] = {
                'program_name': prog_info['name'],
                'department': prog_info['department'],
                'enrolled_students': prog_info['students'],
                'courses_offered': len(courses_in_program),
                'total_weekly_sessions': total_sessions,
                'courses': list(courses_in_program.keys())
            }
        
        return program_analysis
    
    def get_overall_metrics(self):
        """Generate overall system metrics."""
        utilization = self.get_classroom_utilization()
        workload = self.get_faculty_workload()
        conflicts = self.detect_conflicts()
        expertise = self.get_expertise_matching()
        
        avg_room_utilization = sum(r['utilization_rate'] for r in utilization.values()) / len(utilization) if utilization else 0
        fair_workload_count = sum(1 for w in workload.values() if w['is_balanced'])
        fair_workload_percentage = (fair_workload_count / len(workload)) * 100 if workload else 0
        
        expertise_match_rate = (expertise['perfect_matches'] / (expertise['perfect_matches'] + expertise['partial_matches'] + expertise['mismatches'])) * 100 if (expertise['perfect_matches'] + expertise['partial_matches'] + expertise['mismatches']) > 0 else 0
        
        return {
            'timestamp': self.analysis_timestamp.isoformat(),
            'average_room_utilization': round(avg_room_utilization, 2),
            'faculty_workload_fairness': round(fair_workload_percentage, 2),
            'total_scheduling_conflicts': conflicts['total_conflicts'],
            'expertise_matching_rate': round(expertise_match_rate, 2),
            'system_efficiency_score': round((avg_room_utilization + fair_workload_percentage + expertise_match_rate) / 3, 2),
            'recommendations': generate_recommendations(avg_room_utilization, fair_workload_percentage, conflicts['total_conflicts'], expertise_match_rate)
        }

def generate_recommendations(room_util, workload_fair, conflicts, expertise_match):
    """Generate system improvement recommendations."""
    recommendations = []
    
    if room_util < 50:
        recommendations.append("Classroom utilization is low. Consider consolidating courses or adjusting schedules.")
    elif room_util > 85:
        recommendations.append("High classroom utilization. Consider adding more rooms or expanding facilities.")
    
    if workload_fair < 70:
        recommendations.append("Faculty workload distribution needs improvement. Review course assignments for fairness.")
    
    if conflicts > 5:
        recommendations.append("Multiple scheduling conflicts detected. Review constraints and re-optimize timetable.")
    
    if expertise_match < 80:
        recommendations.append("Some courses assigned to instructors without matching expertise. Consider reassigning courses.")
    
    if not recommendations:
        recommendations.append("System performing well. Maintain current scheduling practices.")
    
    return recommendations
