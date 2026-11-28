"""
Automated test cases for Case Study 16:
Multi-Day Water Tank Simulation.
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


levels, events, first_day, overflow, shortage = solution.simulate(
    solution.DAYS, solution.START_LEVEL, solution.CAPACITY, solution.THRESHOLD)

check("level after day 1 = 600", levels[0], 600)
check("level after day 2 = 800", levels[1], 800)
check("level after day 3 = 500", levels[2], 500)
check("level after day 4 = 0 (shortage)", levels[3], 0)
check("level after day 5 = 1000 (overflow clipped)", levels[4], 1000)
check("level after day 6 = 990", levels[5], 990)
check("threshold first reached on day 2", first_day, 2)
check("day 4 shortage event", events[3], "SHORTAGE 100 L")
check("day 5 overflow event", events[4], "OVERFLOW 450 L")
check("total overflow = 450 L", overflow, 450)
check("total shortage = 100 L", shortage, 100)

levels, events, first_day, overflow, shortage = solution.simulate(
    [[10, 10], [10, 10]], 100, 1000, 800)
check("threshold never reached returns None", first_day, None)
check("small flows cause no overflow or shortage", (overflow, shortage), (0, 0))

levels, events, first_day, overflow, shortage = solution.simulate(
    [[500, 0]], 400, 1000, 800)
check("single day to 900 hits threshold on day 1", first_day, 1)
check("level 900 has no overflow", levels[0], 900)

levels, events, first_day, overflow, shortage = solution.simulate([], 400, 1000, 800)
check("empty record list handled", (levels, first_day), ([], None))

bad_levels, bad_events, _, _, _ = solution.simulate(
    [[-5, 10]], 400, 1000, 800)
check("negative inflow flagged invalid", bad_events[0], "INVALID RECORD")

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 16)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 16)" % (failed, passed + failed))
    raise SystemExit(1)
