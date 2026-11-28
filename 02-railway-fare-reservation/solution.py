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
