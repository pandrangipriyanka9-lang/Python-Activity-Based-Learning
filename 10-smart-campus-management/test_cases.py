"""
Automated test cases for Case Study 100:
Comprehensive Smart Campus Management Simulation.
Run: python3 test_cases.py
"""
import solution

passed = 0
failed = 0


def check(label, actual, expected):
    global passed, failed
    if actual == expected:
        passed += 1
        print("  PASS: " + label)
    else:
        failed += 1
        print("  FAIL: " + label + " -> expected %r, got %r"
              % (expected, actual))


def reset():
    del solution.students[:]
    del solution.resources[:]
    solution.resources.append(["Rooms", 5])
    solution.resources.append(["Projectors", 3])


reset()
check("add S1 Asha", solution.add_student("S1", "Asha"), "Student added")
check("duplicate ID rejected", solution.add_student("S1", "Ravi"),
      "Invalid or duplicate student")
check("empty name rejected", solution.add_student("S3", ""),
      "Invalid or duplicate student")

check("first session present", solution.record_attendance("S1", "y"),
      "Attendance recorded")
check("second session present", solution.record_attendance("S1", "y"),
      "Attendance recorded")
check("attendance 2/2 = 100%",
      solution.attendance_percent(solution.find_student("S1")), 100.0)
check("bad attendance value rejected", solution.record_attendance("S1", "x"),
      "Invalid attendance")
check("attendance for unknown student", solution.record_attendance("Z9", "y"),
      "Student not found")

check("record mark 85", solution.add_mark("S1", "85"), "Mark recorded")
check("mark 101 rejected", solution.add_mark("S1", "101"), "Invalid mark")
check("non numeric mark rejected", solution.add_mark("S1", "abc"),
      "Invalid mark")
check("average of [85] = 85",
      solution.average_mark(solution.find_student("S1")), 85.0)

check("register Science Fair", solution.register_event("S1", "Science Fair"),
      "Event registered")
check("duplicate event rejected",
      solution.register_event("S1", "Science Fair"),
      "Invalid or duplicate event")
check("unknown student event", solution.register_event("Z9", "Fair"),
      "Student not found")

check("allocate 2 rooms", solution.allocate_resource("Rooms", "2"),
      "Resource allocated")
check("3 rooms left", solution.resources[0][1], 3)
check("allocate 4 rooms rejected", solution.allocate_resource("Rooms", "4"),
      "Invalid or unavailable quantity")
check("zero quantity rejected", solution.allocate_resource("Rooms", "0"),
      "Invalid or unavailable quantity")
check("unknown resource rejected", solution.allocate_resource("Boards", "1"),
      "Resource not found")
check("allocate is case insensitive",
      solution.allocate_resource("rooms", "1"), "Resource allocated")
check("2 rooms left", solution.resources[0][1], 2)

reset()
solution.add_student("S1", "Asha")
solution.record_attendance("S1", "n")
check("attendance 0/1 = 0%", solution.attendance_percent(
      solution.find_student("S1")), 0.0)
check("average with no marks = 0",
      solution.average_mark(solution.find_student("S1")), 0.0)
check("summary reports one student", len(solution.students), 1)

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 100)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 100)" % (failed, passed + failed))
    raise SystemExit(1)
