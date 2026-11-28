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
