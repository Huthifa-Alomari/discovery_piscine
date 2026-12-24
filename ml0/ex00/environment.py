import sys
import time
import math
import random

SEASONS = {
    "spring": (15, 6),
    "summer": (26, 7),
    "autumn": (19, 6),
    "winter": (8, 4),
}

if len(sys.argv) != 2 or sys.argv[1] not in SEASONS:
    print("Error: give a season: spring, summer, autumn or winter", file=sys.stderr)
    sys.exit(1)



average, swing = SEASONS[sys.argv[1]]
step = 0

try:
    while True:
        hour = (step % 48) / 2      # 48 steps = 24 hours
        temp = average + swing * math.sin(2 * math.pi * (hour - 9) / 24)
        temp += random.uniform(-0.3, 0.3)  
        print(f"{temp:.2f}", flush=True)
        time.sleep(1)
        step += 1

except KeyboardInterrupt:
    pass                            
