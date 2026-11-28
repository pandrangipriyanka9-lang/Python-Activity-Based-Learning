# Case Study 16 — Multi-Day Water Tank Simulation

## Problem statement

Process changing inflow and outflow quantities over several days, update the water level, detect overflow and shortage, and determine the first interval in which the tank reaches a specified threshold.

## Objectives

Update a running level with a loop; clip overflow and shortage with conditionals; record events; find the first threshold day without overwriting it.

## Assumptions

Tank capacity 1000 litres, starting level 400 litres, threshold 800 litres. Each day is a list [inflow, outflow]. Level = level + inflow - outflow. If the level exceeds capacity the excess is recorded as overflow and the level is capped at capacity. If the level goes below zero the shortfall is recorded as shortage and the level is set to zero. Only the first day on or above the threshold is reported. Negative inflow or outflow is invalid. Sample data has six days; all data is hypothetical.

## Algorithm

```
1. START
2. level = 400, first day = none
3. READ inflow and outflow for a day
4. IF either value is negative THEN report error and skip
5. level = level + inflow - outflow
6. IF level > 1000 THEN overflow = level - 1000;
     level = 1000; record overflow
7. ELSE IF level < 0 THEN shortage = -level;
     level = 0; record shortage
8. IF level >= 800 and first day not set THEN first day = now
9. PRINT the day row with its event
10. IF more days THEN go to step 3
11. PRINT first threshold day and overflow / shortage totals
12. END
```

## Flowchart

![Flowchart](flowchart.png)

## Pseudocode

```
BEGIN WATER_TANK
    CONST CAP <- 1000, START <- 400, LIMIT <- 800
    level <- START : first <- NONE
    FOR each day IN DAYS DO
        (inflow, outflow) <- day
        IF inflow < 0 OR outflow < 0 THEN PRINT error
        ELSE
            level <- level + inflow - outflow
            event <- ""
            IF level > CAP THEN
                overflow <- level - CAP
                level <- CAP
                event <- "OVERFLOW"
            ELSE IF level < 0 THEN
                shortage <- -level
                level <- 0
                event <- "SHORTAGE"
            IF level >= LIMIT AND first = NONE THEN
                first <- today
            PRINT day, level, event
        END IF
    END FOR
    PRINT first, totals
END
```

## Python source code

```python
"""
Case Study 16: Multi-Day Water Tank Simulation
----------------------------------------------
Syllabus: variables, data types, operators, conditional
statements, loops and lists.
"""

CAPACITY = 1000        # litres
START_LEVEL = 400      # litres
THRESHOLD = 800        # litres

# One record per day: [inflow litres, outflow litres]
DAYS = [
    [300, 100],
    [350, 150],
    [200, 500],
    [100, 700],
    [1500, 50],
    [50, 60],
]


def simulate(records, start, capacity, threshold):
    """Run the tank day by day.

    Returns (levels, events, first_threshold_day, total_overflow,
    total_shortage). Overflow and shortage are clipped to zero level.
    """
    if len(records) == 0:
        return ([], [], None, 0, 0)
    level = start
    levels = []
    events = []
    first_day = None
    total_overflow = 0
    total_shortage = 0
    for i in range(len(records)):
        inflow = records[i][0]
        outflow = records[i][1]
        if inflow < 0 or outflow < 0:
            levels.append(None)
            events.append("INVALID RECORD")
            continue
        level = level + inflow - outflow
        event = ""
        if level > capacity:
            overflow = level - capacity
            total_overflow += overflow
            level = capacity
            event = "OVERFLOW %d L" % overflow
        elif level < 0:
            shortage = -level
            total_shortage += shortage
            level = 0
            event = "SHORTAGE %d L" % shortage
        levels.append(level)
        if level >= threshold and first_day is None:
            first_day = i + 1
            if event == "":
                event = "THRESHOLD REACHED"
            else:
                event += ", THRESHOLD REACHED"
        events.append(event)
    return (levels, events, first_day, total_overflow, total_shortage)


def main():
    levels, events, first_day, overflow, shortage = simulate(
        DAYS, START_LEVEL, CAPACITY, THRESHOLD)
    print("=" * 70)
    print("WATER TANK SIMULATION  (capacity %d L, start %d L, threshold %d L)"
          % (CAPACITY, START_LEVEL, THRESHOLD))
    print("=" * 70)
    print("%-6s %9s %9s %9s  %s" % ("Day", "Inflow", "Outflow", "Level", "Event"))
    print("-" * 70)
    for i in range(len(DAYS)):
        print("%-6d %9d %9d %9s  %s"
              % (i + 1, DAYS[i][0], DAYS[i][1], levels[i], events[i]))
    print("-" * 70)
    if first_day is None:
        print("Threshold %d L was never reached." % THRESHOLD)
    else:
        print("Threshold %d L first reached on day %d." % (THRESHOLD, first_day))
    print("Total overflow: %d L    Total shortage: %d L" % (overflow, shortage))
    print("=" * 70)


if __name__ == "__main__":
    main()
```

## Test cases

17 automated checks in test_cases.py: levels 600, 800, 500, 0, 1000 and 990 for the six days; threshold first reached on day 2; shortage event 100 L on day 4 and overflow event 450 L on day 5; totals 450 L overflow and 100 L shortage; threshold never reached returns none; a 900 L single day hits the threshold on day 1; empty data and negative inflow handled. All 17 pass (test_cases.py).

## Output screenshot

![Output screenshot](output_screenshot.png)

## Conclusion

The simulation updates one level per day with a single loop. Overflow and shortage are clipped before the next day, and the first threshold day is stored once so later days cannot overwrite it.
