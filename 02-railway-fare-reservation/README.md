# Case Study 06 — Railway Fare and Reservation Calculator

## Problem statement

Calculate reservation fares for several passengers using distance slabs, travel classes and age-based concessions, apply reservation fees, and compute cancellation penalties and refunds for cancelled tickets.

## Objectives

Store class rates as tuples of tuples and unpack each passenger record; choose the slab factor with conditionals; apply child and senior concessions; total the revenue with a loop.

## Assumptions

Sample data holds five passengers as tuples of (name, age, distance, class, status, hours before trip). Class rates per km: SL 1.0, 3A 2.0, 2A 3.0, FC 4.0. Distance slabs: up to 100 km full rate, 101-500 km 10% off, above 500 km 20% off. Reservation fee is flat 40. Children below 12 pay 50% of the base fare and seniors 60 or above pay 30% of the base fare. Cancellation penalty is 10% of the paid fare when cancelled at least 24 hours early, otherwise 50%. Unknown class, non-positive age or distance, and bad status are invalid. All data is hypothetical.

## Algorithm

```
1. START
2. READ passenger tuple (name, age, distance, class, status, hours)
3. IF age <= 0 or distance <= 0 or class unknown or status bad
     THEN report invalid record
4. SELECT slab factor from distance (1.0 / 0.9 / 0.8)
5. base = distance x class rate x slab factor
6. IF age < 12 THEN apply 50% concession
     ELSE IF age >= 60 THEN apply 30% concession
7. fare = base + reservation fee 40
8. IF cancelled THEN penalty = 10% or 50% of fare;
     refund = fare - penalty; add penalty to collection
     ELSE add fare to booked revenue
9. IF more passengers THEN go to step 2
10. PRINT booked revenue, penalties, total collected, refunds
11. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN RAILWAY_FARE
    CONST FEE <- 40
    FOR each passenger IN PASSENGERS DO
        (name, age, distance, cls, status, hours) <- passenger
        IF age <= 0 OR distance <= 0 THEN PRINT error
        ELSE
            rate <- LOOKUP cls IN CLASS_RATES
            IF distance <= 100 THEN slab <- 1.0
            ELSE IF distance <= 500 THEN slab <- 0.9
            ELSE slab <- 0.8
            base <- distance * rate * slab
            IF age < 12 THEN base <- base * 50 / 100
            ELSE IF age >= 60 THEN base <- base * 70 / 100
            fare <- base + FEE
            IF status = "CANCELLED" THEN
                IF hours >= 24 THEN penalty <- 10% of fare
                ELSE penalty <- 50% of fare
                refund <- fare - penalty
            ELSE booked <- booked + fare
        END IF
    END FOR
    PRINT booked, penalties, total, refunds
END
```

## Python source code

```python
"""
Case Study 06: Railway Fare and Reservation Calculator
------------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, tuples, tuple operations and unpacking.
"""

# (class code, rate per km) stored as tuples
CLASS_RATES = (("SL", 1.0), ("3A", 2.0), ("2A", 3.0), ("FC", 4.0))
RESERVATION_FEE = 40
CHILD_AGE = 12
SENIOR_AGE = 60
CHILD_CONCESSION = 50     # percent off base fare
SENIOR_CONCESSION = 30    # percent off base fare

# Sample passengers: (name, age, distance km, class, status, hours before trip)
PASSENGERS = [
    ("Ravi", 25, 350, "3A", "BOOKED", 0),
    ("Meena", 8, 350, "3A", "BOOKED", 0),
    ("Gopal", 65, 120, "SL", "BOOKED", 0),
    ("Sita", 40, 600, "2A", "CANCELLED", 5),
    ("Kiran", 15, 80, "SL", "BOOKED", 0),
]


def slab_factor(distance):
    """Distance slabs: up to 100 km full rate, 500 km 10% off, above 20% off."""
    if distance <= 100:
        return 1.0
    if distance <= 500:
        return 0.9
    return 0.8


def fare_of(passenger):
    """Reservation fare of one passenger; None if the record is invalid."""
    name, age, distance, cls, status, hours = passenger
    if age <= 0 or distance <= 0:
        return None
    rate = 0.0
    for code, value in CLASS_RATES:
        if code == cls:
            rate = value
    if rate == 0.0 or status not in ("BOOKED", "CANCELLED"):
        return None
    base = distance * rate * slab_factor(distance)
    if age < CHILD_AGE:
        base = base * (100 - CHILD_CONCESSION) / 100
    elif age >= SENIOR_AGE:
        base = base * (100 - SENIOR_CONCESSION) / 100
    return round(base + RESERVATION_FEE, 2)


def cancellation_penalty(paid, hours_before):
    """10% penalty when cancelled at least 24 hours early, else 50%."""
    if hours_before >= 24:
        return round(paid * 10 / 100, 2)
    return round(paid * 50 / 100, 2)


def main():
    print("=" * 92)
    print("RAILWAY RESERVATION SLIP")
    print("=" * 92)
    print("%-8s %4s %11s %6s %10s %10s" % (
        "Name", "Age", "Distance", "Class", "Fare", "Status"))
    print("-" * 92)
    booked_total = 0.0
    penalty_total = 0.0
    refund_total = 0.0
    for passenger in PASSENGERS:
        name, age, distance, cls, status, hours = passenger
        fare = fare_of(passenger)
        if fare is None:
            print("%-8s invalid record" % name)
            continue
        if status == "BOOKED":
            print("%-8s %4d %9d km %6s %10.2f %10s"
                  % (name, age, distance, cls, fare, status))
            booked_total += fare
        else:
            penalty = cancellation_penalty(fare, hours)
            refund = round(fare - penalty, 2)
            print("%-8s %4d %9d km %6s %10.2f %10s  penalty %.2f, refund %.2f"
                  % (name, age, distance, cls, fare, status, penalty, refund))
            penalty_total += penalty
            refund_total += refund
    print("-" * 92)
    print("Booked revenue: %.2f" % booked_total)
    print("Cancellation penalties: %.2f" % penalty_total)
    print("Total collected: %.2f" % (booked_total + penalty_total))
    print("Refunds issued: %.2f" % refund_total)
    print("=" * 92)


if __name__ == "__main__":
    main()
```

## Test cases

17 automated checks in test_cases.py: fares 670.0, 355.0, 115.6, 1480.0 and 120.0 for the five passengers; slab factors 1.0, 0.9 and 0.8 with the 500 km boundary; cancellation penalties 740.0 (5 hours early) and 148.0 (24 or 30 hours early); unknown class, zero distance, negative age and bad status rejected; booked revenue 1260.6. All 17 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

Distance slabs, class rates and concessions are applied with conditionals and loops only. Cancellation penalties and refunds follow the stated rules, and every invalid record is reported instead of priced.
