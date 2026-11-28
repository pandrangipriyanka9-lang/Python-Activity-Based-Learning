"""
Automated test cases for Case Study 31:
String-Based Examination Answer Evaluation.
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
for roll, name, answer in solution.STUDENTS:
    results[roll] = solution.evaluate(answer)

check("Anil: 8 correct, 0 wrong, 0 blank, 32 marks",
      results["T01"], (8, 0, 0, 32))
check("Bea: 7 correct, 1 wrong, 0 blank, 27 marks",
      results["T02"], (7, 1, 0, 27))
check("Chet: 5 correct, 0 wrong, 3 blank, 20 marks",
      results["T03"], (5, 0, 3, 20))
check("Diya: 0 correct, 8 wrong, 0 blank, -8 marks",
      results["T04"], (0, 8, 0, -8))
check("Esha: 0 correct, 0 wrong, 8 blank, 0 marks",
      results["T05"], (0, 0, 8, 0))

check("empty answer string rejected", solution.evaluate(""), None)
check("short answer string rejected", solution.evaluate("ABC"), None)
check("illegal character rejected", solution.evaluate("ABXDABAC"), None)
check("key itself is valid", solution.valid_answer(solution.KEY), True)

scores = [solution.evaluate(a)[3] for r, n, a in solution.STUDENTS]
check("average score = 14.2", sum(scores) / len(scores), 14.2)
check("top score = 32", max(scores), 32)
check("negative marking produces a negative score", min(scores), -8)

pass_score = len(solution.KEY) * solution.CORRECT_MARK * solution.PASS_PERCENT // 100
check("pass mark = 16", pass_score, 16)
check("score 16 passes", 16 >= pass_score, True)
check("score 15 fails", 15 >= pass_score, False)

print()
if failed == 0:
    print("ALL %d TESTS PASSED (Case Study 31)" % passed)
else:
    print("%d OF %d TESTS FAILED (Case Study 31)" % (failed, passed + failed))
    raise SystemExit(1)
