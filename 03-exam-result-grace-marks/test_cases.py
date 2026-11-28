"""
Automated test cases for Case Study 11:
Examination Result and Grace-Mark Validation.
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


results = {}
for roll, name, marks in solution.STUDENTS:
    ok, grace, division, reasons = solution.evaluate(marks)
    results[roll] = (ok, grace, division)

check("Asha passes with distinction", results["S01"], (True, 0, "DISTINCTION"))
check("Bharat passes with 1 grace mark", results["S02"], (True, 1, "PASS"))
check("Chitra passes with 7 grace marks", results["S03"], (True, 7, "SECOND CLASS"))
check("Deepak fails (deficit over 8)", results["S04"], (False, 0, "FAIL"))
check("Esha passes with 9 grace marks", results["S05"], (True, 9, "SECOND CLASS"))
check("Farhan fails (three subjects failed)", results["S06"], (False, 0, "FAIL"))
check("Gita fails (grace total over 10)", results["S07"], (False, 0, "FAIL"))
check("Hema passes with all 35s", results["S08"], (True, 0, "PASS"))

check("marks above 100 rejected", solution.check_marks([90, 90, 101, 90, 90]), False)
check("negative mark rejected", solution.check_marks([90, -1, 90, 90, 90]), False)
check("wrong subject count rejected", solution.check_marks([90, 90, 90]), False)
check("valid marks accepted", solution.check_marks([35, 100, 0, 67, 88]), True)

ok, grace, division, reasons = solution.evaluate([80, 80, 80, 80, 80])
check("aggregate 80 gives DISTINCTION", (ok, division), (True, "DISTINCTION"))
ok, grace, division, reasons = solution.evaluate([70, 70, 70, 70, 70])
check("aggregate 70 gives FIRST CLASS", (ok, division), (True, "FIRST CLASS"))
ok, grace, division, reasons = solution.evaluate([25, 35, 35, 35, 35])
check("single subject deficit 10 fails", (ok, grace), (False, 0))

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 11)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 11)" % (failed, passed + failed))
    raise SystemExit(1)
