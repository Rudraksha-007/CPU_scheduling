from gantt import GanttChart
# preemptive STF

def srtf(processes):
    # 1. prepare
    for p in processes:
        p["remaining"] = p["burst"]
        p["completion"] = None
    
    time = 0
    completed = 0
    n = len(processes)
    timeline = []

    # 2. simulate
    while completed < n:
        eligible = [p for p in processes if p["arrival"] <= time and p["remaining"] > 0]

        if eligible:
            current = min(eligible, key=lambda p: p["remaining"])
            current["remaining"] -= 1
            timeline.append((time, current["id"]))
            time += 1

            if current["remaining"] == 0:
                current["completion"] = time
                completed += 1
        else:
            timeline.append((time, None))
            time += 1

    # 3. compress timeline
    gantt_data =GanttChart()
    if timeline:
        start = 0
        current = timeline[0][1]
        for t, pid in timeline[1:] + [(time, None)]:
            if pid != current:
                if current is not None:
                    gantt_data.add_task(current, start, t)
                start = t
                current = pid

    return gantt_data


processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 2, "burst": 4},
    {"id": "P3", "arrival": 4, "burst": 1},
    {"id": "P4", "arrival": 5, "burst": 4},
    {"id": "P5", "arrival": 6, "burst": 2},
    {"id": "P6", "arrival": 8, "burst": 3},
]

# processes = [
#     {"id": "P1", "arrival": 0, "burst": 5},
#     {"id": "P2", "arrival": 2, "burst": 3},
#     {"id": "P3", "arrival": 4, "burst": 1},
# ]
gantt = srtf(processes)
gantt.plot() 