# Case Study 18 — Fuel Consumption and Route Comparison

## Problem statement

Calculate the fuel required and the journey cost for several vehicles over one route using distance, mileage, fuel price and reserve requirements, and identify the lowest-cost feasible option.

## Objectives

Unpack vehicle tuples; compute trip fuel, reserve fuel and cost with operators; test feasibility with a conditional; keep the cheapest feasible option with a loop.

## Assumptions

The journey is 480 km. Each vehicle is a tuple (name, mileage km per litre, price per litre, tank litres, reserve percent). Trip fuel = distance / mileage. Reserve fuel = trip fuel x reserve percent / 100. A vehicle is feasible when trip plus reserve fits inside the tank (exactly equal is allowed). Cost  = total fuel x price, rounded to two places. Non-positive mileage, price or tank, or a negative reserve percent, is invalid. Sample data has five vehicles; all data is hypothetical.

## Algorithm

```
1. START
2. READ vehicle tuple (name, mileage, price, tank, reserve)
3. IF any field invalid THEN report and skip
4. trip = 480 / mileage
5. reserve = trip x reserve percent / 100
6. total = trip + reserve
7. IF total <= tank THEN feasible; cost = total x price;
     keep it if it is cheaper than the best so far
     ELSE mark infeasible
8. PRINT the vehicle row
9. IF more vehicles THEN go to step 2
10. PRINT the cheapest feasible vehicle
11. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN ROUTE_COMPARE
    CONST DIST <- 480
    best <- NONE
    FOR each vehicle IN VEHICLES DO
        (name, mileage, price, tank, reserve) <- vehicle
        IF mileage <= 0 OR price <= 0 OR tank <= 0
           OR reserve < 0 THEN PRINT invalid
        ELSE
            trip <- DIST / mileage
            reserveFuel <- trip * reserve / 100
            total <- trip + reserveFuel
            IF total <= tank THEN
                cost <- total * price
                IF best = NONE OR cost < best.cost THEN
                    best <- (name, cost)
                feasible <- TRUE
            ELSE feasible <- FALSE
            PRINT row
        END IF
    END FOR
    PRINT best
END
```

## Python source code

```python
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
```

## Test cases

15 automated checks in test_cases.py: Bike trip 10.67 L, total 11.73 L, cost 1196.80 and feasible; Car total 29.33 L cost 3080.0; SUV total 44.0 L cost 4840.0; Old Car needs 75 L but holds 30 L so infeasible; Scooter needs 15.77 L but holds 6 L so infeasible; cheapest feasible vehicle is Bike; zero mileage and negative reserve rejected; a tank that exactly fits stays feasible. All 15 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

Feasibility is decided before cost is compared, so an unaffordable tank can never win. The reserve rule is applied as an extra fuel load, and only the syllabus operators and conditionals are needed.
