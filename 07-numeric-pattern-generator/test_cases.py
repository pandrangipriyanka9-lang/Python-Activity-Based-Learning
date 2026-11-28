"""
Automated test cases for Case Study 27:
Advanced Numeric Pattern Generator.
Run: python3 test_cases.py
"""
import io
import sys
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


def capture(func, *args):
    """Run a pattern function and return its printed lines."""
    buffer = io.StringIO()
    old = sys.stdout
    sys.stdout = buffer
    try:
        func(*args)
    finally:
        sys.stdout = old
    return buffer.getvalue().split("\n")


lines = [l for l in capture(solution.hollow_diamond, 5) if l != ""]
check("diamond of size 5 has 9 rows", len(lines), 9)
check("diamond top row is 1", lines[0].strip(), "1")
check("diamond second row is 1 2 1", lines[1].strip(), "1 2 1")
check("diamond centre row is hollow", lines[4].strip(), "1" + " " * 15 + "1")
check("diamond bottom row is 1", lines[8].strip(), "1")
check("rows are padded for centring", lines[0].startswith("    "), True)

lines = [l for l in capture(solution.number_pyramid, 5) if l != ""]
check("pyramid of size 5 has 5 rows", len(lines), 5)
check("pyramid top row is 1", lines[0].strip(), "1")
check("pyramid last row is 1 2 3 4 5 4 3 2 1",
      lines[4].strip(), "1 2 3 4 5 4 3 2 1")

lines = capture(solution.hollow_diamond, 4)
check("even diamond size rejected",
      lines[0].strip(), "Diamond size must be an odd number >= 3")
lines = capture(solution.hollow_diamond, 1)
check("diamond size 1 rejected",
      lines[0].strip(), "Diamond size must be an odd number >= 3")
lines = capture(solution.number_pyramid, 0)
check("pyramid size 0 rejected",
      lines[0].strip(), "Pyramid size must be between 1 and 9")
lines = capture(solution.number_pyramid, 10)
check("pyramid size 10 rejected",
      lines[0].strip(), "Pyramid size must be between 1 and 9")

lines = capture(solution.hollow_diamond, 3)
check("size 3 diamond has 5 rows", len([l for l in lines if l != ""]), 5)
check("size 3 diamond centre row is hollow", lines[2].strip(), "1       1")

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 27)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 27)" % (failed, passed + failed))
    raise SystemExit(1)
