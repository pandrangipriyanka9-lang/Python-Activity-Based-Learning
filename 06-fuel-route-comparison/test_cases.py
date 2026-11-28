"""
Automated test cases for Case Study 18:
Fuel Consumption and Route Comparison.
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


plans = [solution.plan(v) for v in solution.VEHICLES]

check("Bike trip fuel = 10.67 L", plans[0][0], 10.67)
check("Bike total with reserve = 11.73 L", plans[0][2], 11.73)
check("Bike is feasible", plans[0][3], True)
check("Bike cost = 1196.80", plans[0][4], 1196.8)
check("Car total with reserve = 29.33 L", plans[1][2], 29.33)
check("Car cost = 3080.0", plans[1][4], 3080.0)
check("SUV total with reserve = 44.0 L", plans[2][2], 44.0)
check("SUV cost = 4840.0", plans[2][4], 4840.0)
check("Old Car needs 75 L but holds 30 L", (plans[3][2], plans[3][3]),
      (75.0, False))
check("Scooter needs 15.77 L but holds 6 L", (plans[4][2], plans[4][3]),
      (15.77, False))

feasible_costs = [(p[4], v[0]) for v, p in zip(solution.VEHICLES, plans)
                  if p[3]]
feasible_costs.sort()
check("cheapest feasible vehicle = Bike", feasible_costs[0][1], "Bike")

check("mileage zero rejected", solution.plan(("X", 0, 100, 10, 10)), None)
check("negative reserve percent rejected",
      solution.plan(("X", 20, 100, 10, -5)), None)

# Exactly enough fuel for the trip plus reserve must stay feasible.
tight = ("Tight", 40, 100, 12, 10)   # 480/40 = 12, reserve 1.2 -> 13.2 > 12
check("tight tank is not feasible", solution.plan(tight)[3], False)
exact = ("Exact", 40, 100, 13.2, 10)  # total = 13.2 exactly
check("exact fit stays feasible", solution.plan(exact)[3], True)

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 18)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 18)" % (failed, passed + failed))
    raise SystemExit(1)
