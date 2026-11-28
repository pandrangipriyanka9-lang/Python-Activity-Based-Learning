# Case Study 04 — Employee Payroll and Deduction Analysis

## Problem statement

Design a payroll system that finds the gross salary of every employee from basic pay, allowances, overtime and incentives, applies progressive deductions, and prints a formatted salary statement.

## Objectives

Use operators and conditional statements for allowances and tax slabs; iterate over employee tuples with loops; unpack each record; print an aligned statement with string formatting.

## Assumptions

Sample data holds five employees as tuples of (name, basic, overtime hours, performance percent). DA is 40% and HRA 20% of basic. Overtime is paid at basic/200 per hour (200 working hours). Incentive is 10% of basic at 100% performance, 5% from 90%, else 0. Deductions: PF 12% of basic, professional tax flat 200, income tax 5% on income between 50000 and 80000 and 10% above 80000. Negative basic pay or overtime is invalid. All figures are hypothetical.

## Algorithm

```
1. START
2. READ employee tuple (name, basic, overtime, performance)
3. IF basic <= 0 or overtime < 0 THEN report invalid record
4. COMPUTE DA = 40% and HRA = 20% of basic
5. COMPUTE overtime pay = overtime hours x (basic / 200)
6. COMPUTE incentive from performance band
7. gross = basic + DA + HRA + overtime + incentive
8. COMPUTE PF, professional tax and progressive income tax
9. net = gross - deductions
10. PRINT one statement row
11. IF more employees THEN go to step 2
12. PRINT total gross and total net
13. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN PAYROLL
    FOR each employee IN EMPLOYEES DO
        (name, basic, ot, performance) <- employee
        IF basic <= 0 OR ot < 0 THEN
            PRINT "invalid record"
        ELSE
            da <- basic * 40 / 100
            hra <- basic * 20 / 100
            otpay <- ot * (basic / 200)
            IF performance >= 100 THEN incentive <- 10% of basic
            ELSE IF performance >= 90 THEN incentive <- 5%
            ELSE incentive <- 0
            gross <- basic + da + hra + otpay + incentive
            pf <- 12% of basic
            tax <- 5% on (gross - 50000) if gross > 50000
                   plus 10% on (gross - 80000) if gross > 80000
            net <- gross - pf - 200 - tax
            PRINT row
        END IF
    END FOR
    PRINT totals
END
```

## Python source code

```python
"""
Case Study 04: Employee Payroll and Deduction Analysis
------------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, tuples, tuple unpacking and strings.
"""

# Allowances are percentages of basic pay.
DA_PERCENT = 40
HRA_PERCENT = 20
OT_HOURS_BASE = 200      # basic pay covers 200 work hours
PF_PERCENT = 12
PROFESSIONAL_TAX = 200
TAX_SLAB_ONE = 50000     # 5% on income above this
TAX_SLAB_TWO = 80000     # extra 10% on income above this

# Sample data: (name, basic, overtime hours, performance percent)
EMPLOYEES = [
    ("Ramesh", 45000, 10, 95),
    ("Suresh", 75000, 20, 100),
    ("Anita", 30000, 0, 80),
    ("Vijay", 120000, 15, 105),
    ("Lakshmi", 50000, 5, 90),
]


def incentive_of(basic, performance):
    """Incentive: 10% of basic at 100% performance, 5% from 90%, else 0."""
    if performance >= 100:
        return basic * 10 // 100
    if performance >= 90:
        return basic * 5 // 100
    return 0


def income_tax(gross):
    """Progressive tax: 5% on 50000-80000, then 10% above 80000."""
    tax = 0
    if gross > TAX_SLAB_ONE:
        tax += (min(gross, TAX_SLAB_TWO) - TAX_SLAB_ONE) * 5 // 100
    if gross > TAX_SLAB_TWO:
        tax += (gross - TAX_SLAB_TWO) * 10 // 100
    return tax


def payslip(record):
    """Build one salary statement. Returns None for invalid records."""
    name, basic, ot_hours, performance = record     # tuple unpacking
    if basic <= 0 or ot_hours < 0 or performance < 0:
        return None
    da = basic * DA_PERCENT // 100
    hra = basic * HRA_PERCENT // 100
    ot = ot_hours * (basic // OT_HOURS_BASE)
    incentive = incentive_of(basic, performance)
    gross = basic + da + hra + ot + incentive
    pf = basic * PF_PERCENT // 100
    tax = income_tax(gross)
    net = gross - pf - PROFESSIONAL_TAX - tax
    return (name, basic, da, hra, ot, incentive, gross,
            pf, PROFESSIONAL_TAX, tax, net)


def main():
    print("=" * 96)
    print("EMPLOYEE SALARY STATEMENT")
    print("=" * 96)
    print("%-9s %8s %7s %7s %6s %8s %9s %8s %4s %8s %9s" % (
        "Name", "Basic", "DA", "HRA", "OT", "Incent", "Gross",
        "PF", "PT", "Tax", "Net"))
    print("-" * 96)
    total_gross = 0
    total_net = 0
    for record in EMPLOYEES:
        slip = payslip(record)
        if slip is None:
            print("Invalid record:", record[0])
            continue
        name, basic, da, hra, ot, incentive, gross, pf, pt, tax, net = slip
        print("%-9s %8d %7d %7d %6d %8d %9d %8d %4d %8d %9d" % (
            name, basic, da, hra, ot, incentive, gross, pf, pt, tax, net))
        total_gross += gross
        total_net += net
    print("-" * 96)
    print("Total gross: %d    Total net paid: %d" % (total_gross, total_net))
    print("=" * 96)


if __name__ == "__main__":
    main()
```

## Test cases

16 automated checks in test_cases.py: net pay 69575, 118800, 44200, 183600 and 75675 for the five employees; gross values 76500, 135000 and 213000; income tax 0 at gross 50000, 1500 at 80000 and 3500 at 100000; incentive bands 10%, 5% and 0; negative basic pay and negative overtime rejected. All 16 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

The system builds the statement from the syllabus topics only: operators, conditionals, loops, tuples and tuple unpacking. The tax slabs behave progressively, and the printed totals equal the sum of the individual statements.
