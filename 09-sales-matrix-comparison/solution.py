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
