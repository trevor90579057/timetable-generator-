def generate_timetable(events, rooms=3, days=None, slots_per_day=6):
    """
    Generate a timetable from events using greedy placement algorithm.
    - events: list of {'course':str,'teacher':str,'sessions':int}
    - rooms: number of rooms available per timeslot
    - days: list of day names
    - slots_per_day: integer

    Uses a stable greedy placement algorithm that respects room capacity
    and teacher availability constraints.
    """
    if days is None:
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']

    # expand events into individual session instances
    instances = []
    for ev in events:
        for _ in range(ev.get('sessions', 1)):
            instances.append({'course': ev.get('course'), 'teacher': ev.get('teacher')})

    # empty timetable
    timetable = {d: [None] * slots_per_day for d in days}

    # greedy placement algorithm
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
        if not placed:
            # couldn't place - ignore in this demo
            pass

    return timetable
