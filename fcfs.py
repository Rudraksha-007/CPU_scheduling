from gantt import GanttChart

def fcfs(processes):
    time = 0
    gantt = GanttChart()
    for p in sorted(processes, key=lambda x: x["arrival"]):
        start = max(time, p["arrival"])
        finish = start + p["burst"]
        gantt.add_task(p["id"], start, finish)
        time = finish
    return gantt


processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 2, "burst": 3},
    {"id": "P3", "arrival": 4, "burst": 1},
]

gantt = fcfs(processes)
gantt.plot()