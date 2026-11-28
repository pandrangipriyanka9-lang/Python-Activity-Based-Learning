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
