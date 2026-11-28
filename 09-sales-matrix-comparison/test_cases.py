"""
Automated test cases for Case Study 43:
Multi-Branch Sales Matrix Comparison.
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


check("Main Rice total = 625", solution.row_total(solution.SALES[0]), 625)
check("Main Oil total = 1025", solution.row_total(solution.SALES[2]), 1025)
check("City Sugar total = 610", solution.row_total(solution.SALES[5]), 610)
check("Town Tea total = 675", solution.row_total(solution.SALES[11]), 675)

main_totals = [solution.row_total(solution.SALES[i]) for i in range(4)]
city_totals = [solution.row_total(solution.SALES[i]) for i in range(4, 8)]
town_totals = [solution.row_total(solution.SALES[i]) for i in range(8, 12)]

check("Main branch total = 2375", sum(main_totals), 2375)
check("City branch total = 2265", sum(city_totals), 2265)
check("Town branch total = 2005", sum(town_totals), 2005)

check("Main best product index = Oil",
      solution.best_product_index(main_totals), 2)
check("City best product index = Oil",
      solution.best_product_index(city_totals), 2)
check("Town best product index = Tea",
      solution.best_product_index(town_totals), 3)

grand = [main_totals[i] + city_totals[i] + town_totals[i] for i in range(4)]
check("Rice grand total = 1620", grand[0], 1620)
check("Sugar grand total = 1360", grand[1], 1360)
check("Oil grand total = 2345", grand[2], 2345)
check("Tea grand total = 1320", grand[3], 1320)
check("overall best product index = Oil",
      solution.best_product_index(grand), 2)
check("first product wins a tie",
      solution.best_product_index([500, 500, 400]), 0)

check("sample matrix is valid", solution.valid_matrix(solution.SALES), True)
check("wrong number of rows rejected",
      solution.valid_matrix([[1, 2, 3, 4, 5]]), False)
check("wrong day count rejected",
      solution.valid_matrix([[1, 2, 3]] * 12), False)
check("negative sale rejected",
      solution.valid_matrix([[-1, 2, 3, 4, 5]] + [[1, 2, 3, 4, 5]] * 11), False)

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 43)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 43)" % (failed, passed + failed))
    raise SystemExit(1)
