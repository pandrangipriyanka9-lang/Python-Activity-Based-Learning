# Case Study 14 — Warehouse Inventory Reconciliation

## Problem statement

Compare opening stock, incoming quantities, dispatched quantities and recorded closing stock for several products, detect discrepancies, and calculate the replenishment needed to reach the target level.

## Objectives

Unpack product tuples in a loop; compute expected closing stock with operators; flag negative values and differences; find replenishment with a conditional comparison.

## Assumptions

Each record is a tuple (code, name, opening, incoming, dispatched, recorded closing, minimum level). Expected closing is opening + incoming - dispatched. Discrepancy is recorded closing minus expected closing. Replenishment is required when the recorded closing is below the minimum level; the order brings stock to twice the minimum level. Any negative value makes the record invalid. Sample data has five products; all data is hypothetical.

## Algorithm

```
1. START
2. READ product tuple
3. IF any value is negative THEN flag invalid and skip
4. expected = opening + incoming - dispatched
5. discrepancy = recorded closing - expected
6. IF discrepancy is not zero THEN count a discrepancy
7. IF recorded closing < minimum THEN
     replenish = 2 x minimum - recorded closing
     ELSE replenish = 0
8. PRINT the product row
9. IF more products THEN go to step 2
10. PRINT discrepancy, invalid and replenishment totals
11. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN RECONCILE
    FOR each record IN PRODUCTS DO
        (code, name, open, in, out, closing, min) <- record
        IF open < 0 OR in < 0 OR out < 0 OR closing < 0
           OR min < 0 THEN
            PRINT "invalid record"
        ELSE
            expected <- open + in - out
            diff <- closing - expected
            IF diff <> 0 THEN status <- DISCREPANCY
            ELSE status <- OK
            IF closing < min THEN
                replenish <- 2 * min - closing
            ELSE replenish <- 0
            PRINT row
        END IF
    END FOR
    PRINT summary
END
```

## Python source code

```python
"""
Case Study 14: Warehouse Inventory Reconciliation
-------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, lists, tuples and tuple unpacking.
"""

# (code, name, opening, incoming, dispatched, recorded closing, minimum level)
PRODUCTS = [
    ("P101", "Rice", 500, 200, 450, 250, 100),
    ("P102", "Sugar", 300, 100, 350, 40, 80),
    ("P103", "Oil", 150, 0, 60, 90, 50),
    ("P104", "Tea", 80, 40, 50, 70, 75),
    ("P105", "Salt", -5, 50, 20, 25, 30),
]

REPLENISH_TARGET_FACTOR = 2   # order up to twice the minimum level


def reconcile(record):
    """Return a result tuple for one product record."""
    code, name, opening, incoming, dispatched, closing, minimum = record
    if (opening < 0 or incoming < 0 or dispatched < 0
            or closing < 0 or minimum < 0):
        return (code, name, "INVALID", 0, 0, 0, 0)
    expected = opening + incoming - dispatched
    discrepancy = closing - expected
    if closing < minimum:
        replenish = REPLENISH_TARGET_FACTOR * minimum - closing
    else:
        replenish = 0
    status = "OK"
    if discrepancy != 0:
        status = "DISCREPANCY"
    return (code, name, status, expected, closing, discrepancy, replenish)


def main():
    print("=" * 96)
    print("WAREHOUSE INVENTORY RECONCILIATION")
    print("=" * 96)
    print("%-6s %-8s %9s %9s %9s %9s %11s %10s" % (
        "Code", "Product", "Expected", "Recorded", "Difference",
        "Min", "Status", "Replenish"))
    print("-" * 96)
    discrepancies = 0
    invalid = 0
    replenish_total = 0
    for record in PRODUCTS:
        code, name, status, expected, closing, diff, replenish = reconcile(record)
        if status == "INVALID":
            print("%-6s %-8s invalid record (negative value)" % (code, name))
            invalid += 1
            continue
        print("%-6s %-8s %9d %9d %9d %9d %11s %10d"
              % (code, name, expected, closing, diff, record[6],
                 status, replenish))
        if status == "DISCREPANCY":
            discrepancies += 1
        replenish_total += replenish
    print("-" * 96)
    print("Discrepancies: %d    Invalid records: %d    Total replenishment: %d units"
          % (discrepancies, invalid, replenish_total))
    print("=" * 96)


if __name__ == "__main__":
    main()
```

## Test cases

17 automated checks in test_cases.py: expected closings 250, 50, 90 and 70; Rice OK with no replenishment; Sugar discrepancy -10 and replenishment 120; Tea replenishment 80; Salt with negative opening invalid; totals 1 discrepancy, 1 invalid record and 200 units of replenishment; negative incoming and negative closing rejected. All 17 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

The reconciliation uses only lists, tuples, loops and conditionals. Discrepancies and invalid records are separated, so the replenishment total counts real shortages only.
