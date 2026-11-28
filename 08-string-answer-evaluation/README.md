# Case Study 31 — String-Based Examination Answer Evaluation

## Problem statement

Compare each student's answer string against an answer key, count correct, incorrect and unanswered responses, apply negative marking, and produce student-wise results with a topper.

## Objectives

Index two strings with a loop and compare character by character; count with counters; validate length and alphabet before scoring; classify pass and fail against a pass mark.

## Assumptions

The key is ABCDABAC, so there are 8 questions of 4 marks each (maximum 32). A character '-' means unanswered. Correct = +4, incorrect = -1, unanswered = 0, so a score can be negative. An answer string must have the same length as the key and only A-D or '-' characters; anything else is invalid. Pass mark is 50% of the maximum, that is 16. The topper is the highest score, first on a tie. Sample data has five students; all data is hypothetical.

## Algorithm

```
1. START
2. READ roll, name and answer string
3. IF length differs from key or a character is not A-D or '-'
     THEN flag invalid and skip
4. correct = wrong = blank = 0
5. FOR i = 0 TO 7:
     IF answer[i] is '-' THEN blank + 1
     ELSE IF answer[i] = key[i] THEN correct + 1
     ELSE wrong + 1
6. score = 4 x correct - 1 x wrong
7. PRINT counts, score and pass or fail
8. IF more students THEN go to step 2
9. PRINT average score and topper
10. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN ANSWER_EVALUATION
    CONST KEY <- "ABCDABAC", RIGHT <- 4, WRONG <- -1
    FOR each student IN STUDENTS DO
        (roll, name, answer) <- student
        IF LENGTH(answer) <> LENGTH(KEY) OR bad character THEN
            PRINT "INVALID"
        ELSE
            correct <- 0 : wrong <- 0 : blank <- 0
            FOR i <- 0 TO LENGTH(KEY)-1 DO
                IF answer[i] = '-' THEN blank <- blank + 1
                ELSE IF answer[i] = key[i] THEN
                    correct <- correct + 1
                ELSE wrong <- wrong + 1
            END FOR
            score <- correct * RIGHT + wrong * WRONG
            IF score >= 16 THEN PRINT "PASS" ELSE "FAIL"
        END IF
    END FOR
    PRINT average and topper
END
```

## Python source code

```python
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
```

## Test cases

15 automated checks in test_cases.py: Anil 8 correct, 0 wrong, 0 blank, score 32; Bea 7 correct, 1 wrong, 0 blank, score 27; Chet 5 correct, 0 wrong, 3 blank, score 20; Diya 0 correct, 8 wrong, 0 blank, score -8; Esha all unanswered, score 0; empty, short and illegal answer strings rejected; average 14.2, top score 32; pass mark 16 with boundary checks. All 15 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

String indexing and counters are enough for the whole evaluation. Negative marking really lowers a score, invalid strings never enter the totals, and the average and topper come from the same pass over the data.
