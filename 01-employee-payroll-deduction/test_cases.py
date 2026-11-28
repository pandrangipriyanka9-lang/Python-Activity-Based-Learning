"""
Automated test cases for Case Study 04:
Employee Payroll and Deduction Analysis.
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


slips = [solution.payslip(e) for e in solution.EMPLOYEES]
nets = [s[10] for s in slips]
grosses = [s[6] for s in slips]

check("Ramesh net pay = 69575", nets[0], 69575)
check("Suresh net pay = 118800", nets[1], 118800)
check("Anita net pay = 44200", nets[2], 44200)
check("Vijay net pay = 183600", nets[3], 183600)
check("Lakshmi net pay = 75675", nets[4], 75675)
check("Ramesh gross = 76500", grosses[0], 76500)
check("Suresh gross = 135000", grosses[1], 135000)
check("Vijay gross = 213000", grosses[3], 213000)
check("income tax at gross 50000 = 0", solution.income_tax(50000), 0)
check("income tax at gross 80000 = 1500", solution.income_tax(80000), 1500)
check("income tax at gross 100000 = 3500", solution.income_tax(100000), 3500)
check("incentive at 100% = 10% of basic", solution.incentive_of(40000, 100), 4000)
check("incentive at 95% = 5% of basic", solution.incentive_of(40000, 95), 2000)
check("incentive at 80% = 0", solution.incentive_of(40000, 80), 0)
check("negative basic pay rejected", solution.payslip(("X", -1, 0, 90)), None)
check("negative overtime rejected", solution.payslip(("X", 40000, -2, 90)), None)

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 04)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 04)" % (failed, passed + failed))
    raise SystemExit(1)
