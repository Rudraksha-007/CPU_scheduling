from gantt import GanttChart
from collections import deque

def rr(processes, timeQuanta=2):
    time = 0
    completed = 0
    n = len(processes)
    gantt = GanttChart()
    ready_queue = deque()
    processes_copy = [p.copy() for p in processes]
    processes_copy.sort(key=lambda x: x["arrival"])

    while completed < n:

        for p in processes_copy:
            if p["arrival"] <= time and p not in ready_queue and p["burst"] > 0:
                ready_queue.append(p)


        if not ready_queue:
            time = min(p["arrival"] for p in processes_copy if p["burst"] > 0)
            continue

        current = ready_queue.popleft()

        start = max(time, current["arrival"])
        execution_time = min(timeQuanta, current["burst"])
        end = start + execution_time

        gantt.add_task(current["id"], start, end)

        current["burst"] -= execution_time
        time = end

        if current["burst"] > 0:
            ready_queue.append(current)
        else:
            completed += 1

    return gantt

processes = [
    {"id": "A", "arrival": 0,  "burst": 5},
    {"id": "B", "arrival": 2,  "burst": 4},
    {"id": "C", "arrival": 4,  "burst": 1},
    {"id": "D", "arrival": 5,  "burst": 4},
    {"id": "E", "arrival": 6,  "burst": 2},
    {"id": "F", "arrival": 8,  "burst": 3},
]

gantt = rr(processes, timeQuanta=2)
gantt.plot()
