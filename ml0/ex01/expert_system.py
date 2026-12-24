import sys

low, high = 20.0, 24.0
if len(sys.argv) == 3:
    low, high = float(sys.argv[1]), float(sys.argv[2])

indoor = None

try:
    for line in sys.stdin:
        try:
            outside = float(line)
        except ValueError:
            continue

        if indoor is None:
            indoor = outside

        if indoor < low:
            action = "heating"
            indoor += 0.5
        elif indoor > high:
            action = "cooling"
            indoor -= 0.5
        else:
            action = "nothing"
            if indoor < outside:
                indoor = min(indoor + 0.25, outside)
            else:
                indoor = max(indoor - 0.25, outside)

        print(f"{outside:.2f} - {action} - {indoor:.2f}", flush=True)

except KeyboardInterrupt:
    pass
