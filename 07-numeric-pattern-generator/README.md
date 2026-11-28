# Case Study 27 — Advanced Numeric Pattern Generator

## Problem statement

Produce a hollow diamond and a symmetric numeric pyramid from a user-specified size, validate invalid dimensions, and keep the output carefully aligned.

## Objectives

Build rows with nested loops; choose each row's digits with arithmetic on the row number; blank the interior of the diamond; centre every row with spaces; reject invalid sizes.

## Assumptions

The hollow diamond accepts only odd sizes of 3 or more; its height is 2n-1 rows and row k contains the digits 1..k..1 with the interior blanked when k is 3 or more. The pyramid accepts sizes 1 to 9 and prints n rows of 1..row..1. Every row is padded on the left so all rows share the same width. Invalid sizes print a message and no pattern. Digits stay single characters, so alignment never breaks.

## Algorithm

```
1. START
2. READ size n and pattern type
3. IF diamond and n is even or n < 3 THEN print error
   IF pyramid and n outside 1 to 9 THEN print error
4. width = 4n - 3 (widest row)
5. FOR row = 0 TO 2n-2 (diamond) or 1 TO n (pyramid):
     k = distance of the row from the centre
     tokens = 1..k then k-1..1 joined with spaces
     IF diamond and k >= 3 THEN blank the interior
     lead = (width - row width) / 2 spaces
     PRINT lead spaces + row
6. IF more patterns THEN go to step 2
7. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN PATTERN_GENERATOR
    READ n, type
    IF type = DIAMOND THEN
        IF n < 3 OR n mod 2 = 0 THEN PRINT error
        ELSE
            FOR row <- 0 TO 2n-2 DO
                k <- n - ABS(row - (n - 1))
                line <- join(1..k..1)
                IF k >= 3 THEN blank interior of line
                PRINT centred(line)
            END FOR
    ELSE IF type = PYRAMID THEN
        IF n < 1 OR n > 9 THEN PRINT error
        ELSE
            FOR row <- 1 TO n DO
                PRINT centred(join(1..row..1))
            END FOR
        END IF
    END IF
END
```

## Python source code

```python
"""
Case Study 27: Advanced Numeric Pattern Generator
-------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, strings and pattern generation.
"""


def hollow_diamond(n):
    """Print a hollow diamond of height 2n-1 using digits 1..n..1."""
    if n < 3 or n % 2 == 0:
        print("Diamond size must be an odd number >= 3")
        return False
    width = 4 * n - 3          # widest row, for example n=3 -> 9
    for row in range(2 * n - 1):
        k = n - abs(row - (n - 1))       # digit value of this row
        tokens = []
        for value in range(1, k + 1):
            tokens.append(str(value))
        for value in range(k - 1, 0, -1):
            tokens.append(str(value))
        line = " ".join(tokens)
        if k >= 3:                       # hollow interior
            line = line[0] + " " * (len(line) - 2) + line[-1]
        lead = (width - len(line)) // 2
        print(" " * lead + line)
    return True


def number_pyramid(n):
    """Print a symmetric pyramid n rows tall."""
    if n < 1 or n > 9:
        print("Pyramid size must be between 1 and 9")
        return False
    width = 4 * n - 3
    for row in range(1, n + 1):
        tokens = []
        for value in range(1, row + 1):
            tokens.append(str(value))
        for value in range(row - 1, 0, -1):
            tokens.append(str(value))
        line = " ".join(tokens)
        lead = (width - len(line)) // 2
        print(" " * lead + line)
    return True


def main():
    print("=" * 41)
    print("HOLLOW DIAMOND (size 5)")
    print("=" * 41)
    hollow_diamond(5)
    print()
    print("=" * 41)
    print("NUMBER PYRAMID (size 5)")
    print("=" * 41)
    number_pyramid(5)
    print()
    print("=" * 41)
    print("INVALID INPUT TESTS")
    print("=" * 41)
    hollow_diamond(4)
    hollow_diamond(1)
    number_pyramid(0)
    number_pyramid(10)


if __name__ == "__main__":
    main()
```

## Test cases

15 automated checks in test_cases.py: diamond size 5 has 9 rows, top row 1, second row 1 2 1, hollow centre row 1 followed by 15 spaces and 1, bottom row 1, and padded for centring; pyramid size 5 has 5 rows ending with 1 2 3 4 5 4 3 2 1; even diamond size 4, diamond size 1, pyramid size 0 and pyramid size 10 are rejected with messages; size 3 diamond has a hollow centre. All 15 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

Both patterns come from nested loops and simple arithmetic, with no library support. Validation runs before any row is printed, and centring keeps every row on the same width.
