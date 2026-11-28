"""
Case Study 100: Comprehensive Smart Campus Management Simulation
----------------------------------------------------------------
Menu-driven program for student records, attendance, marks,
event registration, resource allocation and summary reporting.
Syllabus: conditional statements, loops, strings, lists,
nested lists, tuples and tuple unpacking.
"""

# Student record: [ID, name, sessions attended, sessions held, marks, events]
students = []

# Resource: [name, available quantity]
resources = [["Rooms", 5], ["Projectors", 3]]


def find_student(sid):
    """Return the student record with the given ID, or None."""
    for s in students:
        if s[0] == sid:
            return s
    return None


def add_student(sid, name):
    """Add a unique, non-empty student record."""
    if not sid or not name or find_student(sid) is not None:
        return "Invalid or duplicate student"
    students.append([sid, name, 0, 0, [], []])
    return "Student added"


def record_attendance(sid, value):
    """Record one attendance session: 'y' or 'n'."""
    s = find_student(sid)
    if s is None:
        return "Student not found"
    if value not in ("y", "n"):
        return "Invalid attendance"
    s[3] += 1
    if value == "y":
        s[2] += 1
    return "Attendance recorded"


def add_mark(sid, raw):
    """Record one mark: an integer 0-100 entered as text."""
    s = find_student(sid)
    if s is None:
        return "Student not found"
    if not raw.isdigit() or int(raw) > 100:
        return "Invalid mark"
    s[4].append(int(raw))
    return "Mark recorded"


def register_event(sid, event):
    """Register a student for an event, once only."""
    s = find_student(sid)
    if s is None:
        return "Student not found"
    if not event or event in s[5]:
        return "Invalid or duplicate event"
    s[5].append(event)
    return "Event registered"


def allocate_resource(name, raw):
    """Allocate stock after checking the name and quantity."""
    found = False
    for item in resources:
        if item[0].lower() == name.lower():
            found = True
            if not raw.isdigit() or int(raw) <= 0 or int(raw) > item[1]:
                return "Invalid or unavailable quantity"
            item[1] -= int(raw)
            return "Resource allocated"
    if not found:
        return "Resource not found"
    return "Invalid or unavailable quantity"


def attendance_percent(s):
    if s[3] == 0:
        return 0.0
    return round(s[2] * 100 / s[3], 1)


def average_mark(s):
    if len(s[4]) == 0:
        return 0.0
    return round(sum(s[4]) / len(s[4]), 1)


def summary():
    """Print all students and the remaining resources."""
    print("Students:", len(students))
    for sid, name, attended, held, marks, events in students:
        print(sid, name, "attendance:", attendance_percent([sid, name, attended, held, marks, events]),
              "%; average:", average_mark([sid, name, attended, held, marks, events]),
              "; events:", events)
    print("Resources:", resources)


def menu():
    """Repeated menu until the user chooses 0."""
    while True:
        print()
        print("1 Add student   2 Attendance   3 Marks   4 Event   "
              "5 Allocate resource   6 Summary   0 Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice == "1":
            sid = input("ID: ").strip()
            name = input("Name: ").strip()
            print(add_student(sid, name))
        elif choice in ("2", "3", "4"):
            sid = input("Student ID: ").strip()
            if choice == "2":
                value = input("Present? (y/n): ").strip().lower()
                print(record_attendance(sid, value))
            elif choice == "3":
                raw = input("Mark (0-100): ").strip()
                print(add_mark(sid, raw))
            else:
                event = input("Event name: ").strip()
                print(register_event(sid, event))
        elif choice == "5":
            name = input("Resource name: ").strip()
            raw = input("Quantity: ").strip()
            print(allocate_resource(name, raw))
        elif choice == "6":
            summary()
        else:
            print("Invalid menu choice")


if __name__ == "__main__":
    menu()
