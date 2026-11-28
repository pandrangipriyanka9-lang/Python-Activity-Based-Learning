"""
Case Study 31: String-Based Examination Answer Evaluation
---------------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, strings and lists.
"""

KEY = "ABCDABAC"
CORRECT_MARK = 4
WRONG_MARK = -1          # negative marking
UNANSWERED = "-"
PASS_PERCENT = 50        # pass mark is 50% of the maximum score

# (roll, name, answer string)
STUDENTS = [
    ("T01", "Anil", "ABCDABAC"),
    ("T02", "Bea", "ABCDABAD"),
    ("T03", "Chet", "AB-D-BA-"),
    ("T04", "Diya", "DCBADCBA"),
    ("T05", "Esha", "--------"),
]


def valid_answer(answer):
    """Answer string must match the key length and use only A-D or '-'."""
    if len(answer) != len(KEY):
        return False
    for ch in answer:
        if ch != UNANSWERED and ch not in "ABCD":
            return False
    return True


def evaluate(answer):
    """Return (correct, wrong, unanswered, score) for one answer string."""
    if not valid_answer(answer):
        return None
    correct = 0
    wrong = 0
    blank = 0
    for i in range(len(KEY)):
        if answer[i] == UNANSWERED:
            blank += 1
        elif answer[i] == KEY[i]:
            correct += 1
        else:
            wrong += 1
    score = correct * CORRECT_MARK + wrong * WRONG_MARK
    return (correct, wrong, blank, score)


def main():
    maximum = len(KEY) * CORRECT_MARK
    pass_score = maximum * PASS_PERCENT // 100
    print("=" * 74)
    print("EXAMINATION ANSWER EVALUATION  (key: %s, max score: %d)"
          % (KEY, maximum))
    print("=" * 74)
    print("%-6s %-9s %8s %7s %11s %7s %7s" % (
        "Roll", "Name", "Correct", "Wrong", "Unanswered", "Score", "Result"))
    print("-" * 74)
    best_score = None
    best_name = ""
    total = 0
    count = 0
    for roll, name, answer in STUDENTS:
        result = evaluate(answer)
        if result is None:
            print("%-6s %-9s INVALID answer string" % (roll, name))
            continue
        correct, wrong, blank, score = result
        verdict = "PASS" if score >= pass_score else "FAIL"
        print("%-6s %-9s %8d %7d %11d %7d %7s"
              % (roll, name, correct, wrong, blank, score, verdict))
        total += score
        count += 1
        if best_score is None or score > best_score:
            best_score = score
            best_name = name
    print("-" * 74)
    if count > 0:
        print("Average score: %.1f    Topper: %s (%d)"
              % (total / count, best_name, best_score))
    print("=" * 74)


if __name__ == "__main__":
    main()
