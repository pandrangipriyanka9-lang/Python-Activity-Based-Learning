"""
Case Study 11: Examination Result and Grace-Mark Validation
-----------------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, lists and strings.
"""

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "CS"]
PASS_MARK = 35
MAX_MARK = 100
MAX_GRACE_PER_SUBJECT = 8   # a subject may be raised by at most 8 marks
MAX_GRACE_SUBJECTS = 2      # grace in at most two subjects
MAX_TOTAL_GRACE = 10        # total grace marks at most 10

# [roll, name, marks of five subjects]
STUDENTS = [
    ["S01", "Asha", [88, 92, 85, 90, 95]],
    ["S02", "Bharat", [40, 38, 42, 36, 34]],
    ["S03", "Chitra", [30, 33, 80, 85, 90]],
    ["S04", "Deepak", [25, 32, 70, 75, 80]],
    ["S05", "Esha", [30, 31, 85, 85, 85]],
    ["S06", "Farhan", [30, 32, 34, 80, 85]],
    ["S07", "Gita", [27, 30, 88, 90, 92]],
    ["S08", "Hema", [35, 35, 35, 35, 35]],
]


def check_marks(marks):
    """Every subject must be an integer 0-100 and there must be five marks."""
    if len(marks) != len(SUBJECTS):
        return False
    for m in marks:
        if not isinstance(m, int) or m < 0 or m > MAX_MARK:
            return False
    return True


def evaluate(marks):
    """Return (passed, grace, division, reasons) for one mark list."""
    if not check_marks(marks):
        return (False, 0, "INVALID", ["mark list is invalid"])
    failed = []
    for i in range(len(marks)):
        if marks[i] < PASS_MARK:
            failed.append((i, PASS_MARK - marks[i]))
    grace = 0
    reasons = []
    if len(failed) == 0:
        pass
    elif len(failed) > MAX_GRACE_SUBJECTS:
        for i, gap in failed:
            reasons.append("%s failed with %d (grace not allowed: more than %d subjects failed)"
                           % (SUBJECTS[i], marks[i], MAX_GRACE_SUBJECTS))
        return (False, 0, "FAIL", reasons)
    else:
        eligible = True
        for i, gap in failed:
            if gap > MAX_GRACE_PER_SUBJECT:
                eligible = False
                reasons.append("%s failed with %d (deficit %d exceeds grace limit %d)"
                               % (SUBJECTS[i], marks[i], gap, MAX_GRACE_PER_SUBJECT))
        if eligible:
            total_gap = 0
            for i, gap in failed:
                total_gap += gap
            if total_gap > MAX_TOTAL_GRACE:
                for i, gap in failed:
                    reasons.append("total grace %d would exceed %d"
                                   % (total_gap, MAX_TOTAL_GRACE))
                return (False, 0, "FAIL", reasons)
            grace = total_gap
        else:
            return (False, 0, "FAIL", reasons)
    total = 0
    for m in marks:
        total += m
    aggregate = total / len(marks)
    if aggregate >= 80:
        division = "DISTINCTION"
    elif aggregate >= 70:
        division = "FIRST CLASS"
    elif aggregate >= 60:
        division = "SECOND CLASS"
    else:
        division = "PASS"
    return (True, grace, division, reasons)


def main():
    print("=" * 78)
    print("EXAMINATION RESULT WITH GRACE MARKS")
    print("=" * 78)
    passed_count = 0
    fail_count = 0
    total_grace = 0
    for roll, name, marks in STUDENTS:
        if not check_marks(marks):
            print("%s %s : INVALID MARKS" % (roll, name))
            fail_count += 1
            continue
        ok, grace, division, reasons = evaluate(marks)
        line = "%s %-8s" % (roll, name)
        for m in marks:
            line += " %3d" % m
        print(line)
        if ok:
            if grace > 0:
                print("        PASS after grace of %d mark(s)  ->  %s"
                      % (grace, division))
            else:
                print("        PASS  ->  %s" % division)
            passed_count += 1
            total_grace += grace
        else:
            print("        FAIL")
            for r in reasons:
                print("           - %s" % r)
            fail_count += 1
        print()
    print("-" * 78)
    print("Passed: %d    Failed: %d    Total grace marks used: %d"
          % (passed_count, fail_count, total_grace))
    print("=" * 78)


if __name__ == "__main__":
    main()
