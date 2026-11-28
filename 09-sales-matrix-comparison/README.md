# Case Study 43 — Multi-Branch Sales Matrix Comparison

## Problem statement

Store product sales across three branches and five days in nested lists, calculate product and branch totals, compare the branches, and identify the best-performing product of each branch.

## Objectives

Walk a nested list with nested loops; total rows with a helper; find maxima where the first entry wins a tie; rank branches with a selection sort.

## Assumptions

Three branches (Main, City, Town) and four products (Rice, Sugar, Oil, Tea) with five daily sales values each, held as one flat list of 12 rows in branch-major order. Row total is the sum of the five days. Branch total is the sum of its four products. The best product of a branch is the largest product total, first product wins a tie. The matrix is valid only with 12 rows of 5 non-negative values. All sales are in rupees and hypothetical.

## Algorithm

```
1. START
2. IF the matrix is not 12 rows of 5 non-negative values
     THEN print error and stop
3. FOR each branch:
     FOR each product: total the five daily values
     branch total = sum of its product totals
     best product = largest product total (first wins ties)
4. Rank branches by branch total, highest first
5. Sum every product across the branches (grand totals)
6. best overall product = largest grand total
7. PRINT the report
8. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN SALES_MATRIX
    IF NOT valid_matrix(SALES) THEN PRINT error
    ELSE
        FOR b <- 0 TO 2 DO
            totals <- []
            FOR p <- 0 TO 3 DO
                row <- SALES[b * 4 + p]
                totals.append(SUM(row))
                grand[p] <- grand[p] + totals[p]
            END FOR
            branchTotal[b] <- SUM(totals)
            best[b] <- FIRST index of maximum in totals
            PRINT branch report
        END FOR
        sort branchTotal descending (selection sort)
        PRINT grand totals and overall best product
    END IF
END
```

## Python source code

```python
"""
Case Study 43: Multi-Branch Sales Matrix Comparison
---------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, lists, nested lists and strings.
"""

BRANCHES = ["Main", "City", "Town"]
PRODUCTS = ["Rice", "Sugar", "Oil", "Tea"]
DAYS = 5

# sales[branch][product] = list of five daily sales in rupees
SALES = [
    [120, 130, 110, 140, 125],   # Main - Rice
    [80, 90, 85, 95, 90],        # Main - Sugar
    [200, 210, 190, 220, 205],   # Main - Oil
    [50, 60, 55, 65, 55],        # Main - Tea
    [100, 110, 105, 115, 105],   # City - Rice
    [120, 125, 115, 130, 120],   # City - Sugar
    [150, 160, 145, 155, 150],   # City - Oil
    [70, 75, 65, 80, 70],        # City - Tea
    [90, 95, 85, 100, 90],       # Town - Rice
    [60, 65, 55, 70, 60],        # Town - Sugar
    [110, 115, 105, 120, 110],   # Town - Oil
    [130, 140, 125, 145, 135],   # Town - Tea
]


def valid_matrix(sales):
    """Need one row per branch-product pair, five nonnegative sales each."""
    if len(sales) != len(BRANCHES) * len(PRODUCTS):
        return False
    for row in sales:
        if len(row) != DAYS:
            return False
        for value in row:
            if value < 0:
                return False
    return True


def row_total(row):
    total = 0
    for value in row:
        total += value
    return total


def best_product_index(totals):
    """Index of the largest total; first product wins a tie."""
    best = 0
    for i in range(1, len(totals)):
        if totals[i] > totals[best]:
            best = i
    return best


def main():
    if not valid_matrix(SALES):
        print("Invalid sales matrix")
        return
    print("=" * 78)
    print("MULTI-BRANCH SALES COMPARISON  (%d days)" % DAYS)
    print("=" * 78)

    branch_totals = []
    product_grand = [0] * len(PRODUCTS)
    index = 0
    for b in range(len(BRANCHES)):
        print("%s branch" % BRANCHES[b])
        print("  %-8s %6s %6s %6s %6s %6s %8s" % (
            "Product", "D1", "D2", "D3", "D4", "D5", "Total"))
        totals = []
        for p in range(len(PRODUCTS)):
            row = SALES[index]
            index += 1
            total = row_total(row)
            totals.append(total)
            product_grand[p] += total
            print("  %-8s %6d %6d %6d %6d %6d %8d"
                  % (PRODUCTS[p], row[0], row[1], row[2], row[3], row[4],
                     total))
        branch_total = 0
        for t in totals:
            branch_total += t
        branch_totals.append(branch_total)
        best = best_product_index(totals)
        print("  Branch total: %d    Best product: %s (%d)"
              % (branch_total, PRODUCTS[best], totals[best]))
        print()

    print("-" * 78)
    print("Branch totals and ranking:")
    order = []
    for b in range(len(BRANCHES)):
        order.append((branch_totals[b], b))
    # selection sort, highest total first
    for i in range(len(order)):
        best = i
        for j in range(i + 1, len(order)):
            if order[j][0] > order[best][0]:
                best = j
        order[i], order[best] = order[best], order[i]
    for rank in range(len(order)):
        total, b = order[rank]
        print("  %d. %-6s %d" % (rank + 1, BRANCHES[b], total))

    print("-" * 78)
    print("Overall product totals:")
    for p in range(len(PRODUCTS)):
        print("  %-8s %d" % (PRODUCTS[p], product_grand[p]))
    best = best_product_index(product_grand)
    print("Best product overall: %s (%d)" % (PRODUCTS[best], product_grand[best]))
    print("=" * 78)


if __name__ == "__main__":
    main()
```

## Test cases

20 automated checks in test_cases.py: row totals 625, 1025, 610 and 675; branch totals 2375, 2265 and 2005; best product Oil for Main and City, Tea for Town; grand totals 1620, 1360, 2345 and 1320 with Oil best overall; first product wins a tie; wrong row count, wrong day count and negative sales rejected. All 20 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

Nested lists hold the whole matrix and nested loops produce every total. Sorting the branch totals gives the ranking directly, and the first-wins tie rule keeps the result deterministic.
