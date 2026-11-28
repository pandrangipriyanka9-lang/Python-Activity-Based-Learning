"""
Case Study 18: Fuel Consumption and Route Comparison
----------------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops, tuples and tuple unpacking.
"""

JOURNEY_KM = 480

# (name, mileage km/litre, fuel price per litre, tank litres, reserve percent)
VEHICLES = [
    ("Bike", 45, 102, 12, 10),
    ("Car", 18, 105, 45, 10),
    ("SUV", 12, 110, 50, 10),
    ("Old Car", 8, 105, 30, 25),
    ("Scooter", 35, 102, 6, 15),
]


def plan(vehicle, distance=JOURNEY_KM):
    """Return (trip fuel, reserve fuel, total fuel, feasible, cost)."""
    name, mileage, price, tank, reserve_pct = vehicle
    if mileage <= 0 or price <= 0 or tank <= 0 or reserve_pct < 0:
        return None
    trip = distance / mileage
    reserve = trip * reserve_pct / 100
    total = trip + reserve
    feasible = total <= tank
    cost = round(total * price, 2)
    return (round(trip, 2), round(reserve, 2), round(total, 2), feasible, cost)


def main():
    print("=" * 88)
    print("ROUTE COMPARISON FOR A %d KM JOURNEY" % JOURNEY_KM)
    print("=" * 88)
    print("%-9s %8s %9s %9s %7s %9s %6s %10s" % (
        "Vehicle", "Mileage", "Trip fuel", "Reserve", "Tank",
        "Total", "Feasible", "Cost"))
    print("-" * 88)
    best_name = None
    best_cost = 0
    for vehicle in VEHICLES:
        name, mileage, price, tank, reserve_pct = vehicle
        result = plan(vehicle)
        if result is None:
            print("%-9s invalid record" % name)
            continue
        trip, reserve, total, feasible, cost = result
        flag = "yes" if feasible else "NO"
        print("%-9s %6d km/l %8.2f L %8.2f L %5d L %7.2f L %6s %9.2f"
              % (name, mileage, trip, reserve, tank, total, flag, cost))
        if feasible and (best_name is None or cost < best_cost):
            best_name = name
            best_cost = cost
    print("-" * 88)
    if best_name is None:
        print("No vehicle can complete the journey with the reserve rule.")
    else:
        print("Most economical feasible option: %s (cost %.2f)"
              % (best_name, best_cost))
    print("=" * 88)


if __name__ == "__main__":
    main()
