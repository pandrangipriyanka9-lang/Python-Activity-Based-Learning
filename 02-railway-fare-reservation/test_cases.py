"""
Automated test cases for Case Study 06:
Railway Fare and Reservation Calculator.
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


fares = [solution.fare_of(p) for p in solution.PASSENGERS]

check("Ravi (3A, 350 km) fare = 670.0", fares[0], 670.0)
check("Meena (child, 3A, 350 km) fare = 355.0", fares[1], 355.0)
check("Gopal (senior, SL, 120 km) fare = 115.6", fares[2], 115.6)
check("Sita (2A, 600 km) fare = 1480.0", fares[3], 1480.0)
check("Kiran (SL, 80 km) fare = 120.0", fares[4], 120.0)

check("slab up to 100 km = full rate", solution.slab_factor(100), 1.0)
check("slab 101-500 km = 10% off", solution.slab_factor(350), 0.9)
check("slab above 500 km = 20% off", solution.slab_factor(600), 0.8)
check("slab boundary 500 km still 0.9", solution.slab_factor(500), 0.9)

check("cancel 5 hours early = 50% penalty",
      solution.cancellation_penalty(1480.0, 5), 740.0)
check("cancel 24 hours early = 10% penalty",
      solution.cancellation_penalty(1480.0, 24), 148.0)
check("cancel 30 hours early = 10% penalty",
      solution.cancellation_penalty(1480.0, 30), 148.0)

check("unknown class rejected",
      solution.fare_of(("X", 25, 100, "1A", "BOOKED", 0)), None)
check("zero distance rejected",
      solution.fare_of(("X", 25, 0, "SL", "BOOKED", 0)), None)
check("negative age rejected",
      solution.fare_of(("X", -5, 100, "SL", "BOOKED", 0)), None)
check("bad status rejected",
      solution.fare_of(("X", 25, 100, "SL", "PENDING", 0)), None)

total_booked = sum(f for f, p in zip(fares, solution.PASSENGERS)
                   if p[4] == "BOOKED")
check("total booked revenue = 1260.6", round(total_booked, 2), 1260.6)

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 06)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 06)" % (failed, passed + failed))
    raise SystemExit(1)
