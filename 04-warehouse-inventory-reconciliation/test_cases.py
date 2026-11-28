"""
Automated test cases for Case Study 14:
Warehouse Inventory Reconciliation.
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


rows = [solution.reconcile(r) for r in solution.PRODUCTS]

check("Rice expected closing = 250", rows[0][3], 250)
check("Rice has no discrepancy", rows[0][2], "OK")
check("Rice needs no replenishment", rows[0][6], 0)
check("Sugar expected closing = 50", rows[1][3], 50)
check("Sugar discrepancy = -10", rows[1][5], -10)
check("Sugar replenishment = 120", rows[1][6], 120)
check("Oil expected closing = 90", rows[2][3], 90)
check("Oil has no discrepancy", rows[2][2], "OK")
check("Tea expected closing = 70", rows[3][3], 70)
check("Tea below minimum needs 80", rows[3][6], 80)
check("Salt with negative opening is invalid", rows[4][2], "INVALID")

discrepancies = sum(1 for r in rows if r[2] == "DISCREPANCY")
invalids = sum(1 for r in rows if r[2] == "INVALID")
replenish_total = sum(r[6] for r in rows if r[2] != "INVALID")
check("exactly one discrepancy", discrepancies, 1)
check("exactly one invalid record", invalids, 1)
check("total replenishment = 200 units", replenish_total, 200)

check("negative incoming rejected",
      solution.reconcile(("X", "Y", 10, -5, 5, 10, 5))[2], "INVALID")
check("negative closing rejected",
      solution.reconcile(("X", "Y", 10, 5, 5, -1, 5))[2], "INVALID")
check("matching counts are OK",
      solution.reconcile(("X", "Y", 10, 5, 5, 10, 5))[2], "OK")

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 14)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 14)" % (failed, passed + failed))
    raise SystemExit(1)
