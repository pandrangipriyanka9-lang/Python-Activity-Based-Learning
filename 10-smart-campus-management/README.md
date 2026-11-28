# Case Study 100 — Comprehensive Smart Campus Management Simulation

## Problem statement

Build a menu-driven program that manages student records, attendance, marks, event registration and shared resources, and prints a summary report.

## Objectives

Integrate nested records, validation and reporting in one menu loop; find students with a linear search; update lists and nested lists in place; keep resource stock correct.

## Assumptions

Data exists in memory only. Student IDs are unique; each student record is a list of (ID, name, sessions attended, sessions held, marks, events). Marks are integers 0-100. Attendance is recorded one session at a time as y or n. An event cannot be registered twice by one student. Resources start with 5 rooms and 3 projectors and allocation reduces the stock; a quantity above the stock or a zero quantity is rejected. Menu: 1 add student, 2 attendance, 3 marks, 4 event, 5 allocate resource, 6 summary, 0 exit. All data is hypothetical.

## Algorithm

```
1. START
2. DISPLAY menu and READ choice
3. IF choice = 0 THEN stop
4. IF choice = 1 THEN read ID and name;
     reject empty or duplicate student; else append record
5. IF choice is 2, 3 or 4 THEN read student ID;
     if not found report; else record attendance (y/n),
     mark (0-100 integer) or new event (no duplicates)
6. IF choice = 5 THEN read resource name and quantity;
     reject unknown name, zero or more than stock;
     else subtract from stock
7. IF choice = 6 THEN print every student with attendance,
     average and events, then the remaining resources
8. ELSE print invalid menu choice
9. GO TO step 2
10. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN CAMPUS_SIMULATION
    REPEAT
        DISPLAY menu
        READ choice
        IF choice = 0 THEN STOP
        ELSE IF choice = 1 THEN
            READ sid, name
            IF empty OR duplicate THEN PRINT error
            ELSE append [sid, name, 0, 0, [], []]
        ELSE IF choice IN (2, 3, 4) THEN
            s <- FIND student by sid
            IF s = NONE THEN PRINT "Student not found"
            ELSE IF choice = 2 THEN record y or n session
            ELSE IF choice = 3 THEN record mark 0-100
            ELSE register event once only
        ELSE IF choice = 5 THEN
            FIND resource by name (case insensitive)
            IF missing OR qty <= 0 OR qty > stock THEN error
            ELSE stock <- stock - qty
        ELSE IF choice = 6 THEN
            PRINT attendance, average, events, resources
        ELSE PRINT "Invalid menu choice"
    UNTIL choice = 0
END
```

## Python source code

```python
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
```

## Test cases

25 automated checks in test_cases.py: adding S1 works and a duplicate ID or empty name is rejected; attendance 2/2 gives 100% and an unknown student or a bad value is rejected; mark 85 is recorded while 101 and text marks are rejected; an event is registered once and a duplicate is rejected; allocating 2 rooms leaves 3, allocating 4 or 0 is rejected, an unknown resource is rejected and the match is case insensitive; attendance 0/1 gives 0% and an average with no marks is 0. All 25 pass (test_cases.py), and the full menu trace is in output.txt.

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

The menu loop combines every syllabus topic: conditional choices, loops, strings, lists, nested lists and record unpacking. Restarting the program clears the records, because persistence and login are outside this syllabus.
