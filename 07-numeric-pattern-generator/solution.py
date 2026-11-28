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
