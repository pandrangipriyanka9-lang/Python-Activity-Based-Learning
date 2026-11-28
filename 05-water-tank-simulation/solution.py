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
