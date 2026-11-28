# Case Study 11 — Examination Result and Grace-Mark Validation

## Problem statement

Process marks across five subjects, apply subject-wise pass criteria and a specified grace-mark policy, and generate the final result and division of every student without crossing the maximum mark.

## Objectives

Validate mark lists with conditionals; find failing subjects with a loop; apply grace only when every rule allows it; classify students by aggregate.

## Assumptions

Five subjects of 100 marks each, pass mark 35. Grace rules: a subject may be raised by at most 8 marks, at most two subjects may receive grace, and the total grace may not exceed 10 marks. If any rule is broken the student fails with reasons. Division after passing: aggregate 80 or more DISTINCTION, 70 or more FIRST CLASS, 60 or more SECOND CLASS, otherwise PASS. Marks must be integers 0-100 and there must be exactly five. Sample data has eight students; all data is hypothetical.

## Algorithm

```
1. START
2. READ student roll, name and five marks
3. IF marks invalid (count or range) THEN report and skip
4. FIND subjects below 35 and their deficits
5. IF no subject failed THEN grace = 0
6. ELSE IF more than two subjects failed THEN fail with reasons
7. ELSE IF any deficit exceeds 8 THEN fail with reasons
8. ELSE IF total deficit exceeds 10 THEN fail with reasons
9. ELSE grace = total deficit (marks raised to 35)
10. aggregate = sum of marks / 5
11. IF passed THEN choose division from aggregate
12. PRINT result, grace used and reasons
13. IF more students THEN go to step 2
14. PRINT pass, fail and total grace summary
15. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN GRACE_VALIDATION
    CONST PASS <- 35, MAXG <- 8, NSUBJ <- 2, TOTG <- 10
    FOR each student IN STUDENTS DO
        (roll, name, marks) <- student
        IF marks invalid THEN PRINT "INVALID MARKS"
        ELSE
            failed <- list of (subject, deficit) below PASS
            IF failed is empty THEN grace <- 0, passed <- TRUE
            ELSE IF LENGTH(failed) > NSUBJ THEN
                passed <- FALSE, report reasons
            ELSE IF any deficit > MAXG THEN
                passed <- FALSE, report reasons
            ELSE IF sum of deficits > TOTG THEN
                passed <- FALSE, report reasons
            ELSE
                grace <- sum of deficits, passed <- TRUE
            aggregate <- SUM(marks) / 5
            IF passed THEN
                IF aggregate >= 80 THEN division <- DISTINCTION
                ELSE IF aggregate >= 70 THEN FIRST CLASS
                ELSE IF aggregate >= 60 THEN SECOND CLASS
                ELSE division <- PASS
            PRINT result
        END IF
    END FOR
END
```

## Python source code

```python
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
```

## Test cases

15 automated checks in test_cases.py: Asha DISTINCTION with no grace; Bharat passes with 1 grace mark; Chitra passes with 7 grace marks and SECOND CLASS; Deepak fails (deficit over 8); Esha passes with 9 grace marks; Farhan fails (three subjects); Gita fails (grace total over 10); Hema passes with all 35s; marks above 100, negative marks and wrong subject count rejected; division boundaries 80 and 70 checked. All 15 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

Grace is applied only when all three rules hold, so no student passes a subject beyond 35 and the total grace stays within 10. Every failure prints its exact reason, which makes the policy auditable.
